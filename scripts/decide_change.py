from __future__ import annotations

import argparse
import json
from dataclasses import asdict
from pathlib import Path

from inference_engine.benchmarking.change_gate import (
    evaluate_change_gate,
    load_change_gate_policy,
    write_change_gate_result,
)
from inference_engine.benchmarking.context_store import SQLiteBenchmarkContextStore
from inference_engine.benchmarking.decision_report import (
    build_decision_payload,
    write_decision_json,
    write_decision_markdown,
)
from inference_engine.benchmarking.experiment_provenance import (
    ExperimentProvenanceError,
    classify_pre_registration,
    execution_interval_from_standard_logging_payloads,
    load_standard_logging_payloads,
    merge_execution_intervals,
    pre_registration_as_dict,
    require_committed_clean_experiment_spec,
    snapshot_as_dict,
    withdraw_invalid_captured_at,
)
from inference_engine.benchmarking.paired_comparison import (
    audit_workload_pairing,
    compare_paired_runs,
    write_paired_run_evidence,
    write_pairing_audit,
)
from inference_engine.benchmarking.reconciliation import reconcile_run_costs
from inference_engine.benchmarking.segmentation import summarize_segments
from inference_engine.benchmarking.sqlite_ledger import SQLiteBenchmarkLedger
from inference_engine.benchmarking.statistics import PairedBootstrapConfig


def main() -> int:
    parser = argparse.ArgumentParser(
        prog="decide_change",
        description="Pair two stored runs, evaluate the pre-registered Change Gate, and write the decision bundle.",
    )
    parser.add_argument("--experiment-path", required=True)
    parser.add_argument("--sqlite-ledger-path", required=True)
    parser.add_argument("--output-dir", required=True)
    parser.add_argument("--runtime-json", default=None)
    return _run(parser.parse_args())


def _run(args: argparse.Namespace) -> int:
    experiment_path = Path(args.experiment_path)
    experiment = json.loads(experiment_path.read_text(encoding="utf-8"))
    if not isinstance(experiment, dict):
        raise ValueError("experiment file must contain a JSON object")
    try:
        snapshot = require_committed_clean_experiment_spec(experiment_path)
    except ExperimentProvenanceError as exc:
        print(f"experiment_spec_provenance_error={exc}")
        return 2
    policy = load_change_gate_policy(experiment_path)
    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    ledger = SQLiteBenchmarkLedger(Path(args.sqlite_ledger_path))
    contexts = SQLiteBenchmarkContextStore(Path(args.sqlite_ledger_path))
    baseline_run_id = str(experiment["baseline"]["run_id"])
    candidate_run_id = str(experiment["candidate"]["run_id"])
    baseline_contexts = contexts.get_contexts(baseline_run_id)
    candidate_contexts = contexts.get_contexts(candidate_run_id)
    pairing_audit = audit_workload_pairing(
        baseline_contexts=baseline_contexts,
        candidate_contexts=candidate_contexts,
    )
    write_pairing_audit(pairing_audit, output_dir / "pairing-audit.json")
    if pairing_audit.ambiguous:
        print(f"pairing_ambiguous=true reason={pairing_audit.fail_closed_reason}")
        return 2

    baseline_report = ledger.get_report(baseline_run_id)
    candidate_report = ledger.get_report(candidate_run_id)
    statistics = experiment.get("statistics") if isinstance(experiment.get("statistics"), dict) else {}
    evidence = compare_paired_runs(
        baseline_run_id=baseline_run_id,
        candidate_run_id=candidate_run_id,
        baseline_report=baseline_report,
        candidate_report=candidate_report,
        baseline_contexts=baseline_contexts,
        candidate_contexts=candidate_contexts,
        baseline_traces=ledger.get_traces(baseline_run_id),
        candidate_traces=ledger.get_traces(candidate_run_id),
        bootstrap_config=PairedBootstrapConfig(
            confidence_level=float(statistics.get("confidence_level", policy.confidence_level)),
            bootstrap_iterations=int(
                statistics.get("bootstrap_iterations", policy.minimum_bootstrap_iterations)
            ),
            minimum_samples=int(statistics.get("minimum_samples", 30)),
            seed=int(statistics.get("seed", 0)),
        ),
    )
    write_paired_run_evidence(evidence, output_dir / "paired-evidence.json")

    baseline_traces = ledger.get_traces(baseline_run_id)
    candidate_traces = ledger.get_traces(candidate_run_id)
    baseline_routes = ledger.get_routes(baseline_run_id)
    candidate_routes = ledger.get_routes(candidate_run_id)
    baseline_segments = summarize_segments(
        request_contexts=baseline_contexts,
        traces=baseline_traces,
        routes=baseline_routes,
    )
    candidate_segments = summarize_segments(
        request_contexts=candidate_contexts,
        traces=candidate_traces,
        routes=candidate_routes,
    )
    (output_dir / "baseline-segments.json").write_text(
        json.dumps(asdict(baseline_segments), indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    (output_dir / "candidate-segments.json").write_text(
        json.dumps(asdict(candidate_segments), indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )

    gate = evaluate_change_gate(
        evidence=evidence,
        policy=policy,
        baseline_segments=baseline_segments,
        candidate_segments=candidate_segments,
        candidate_quality_pass_count=candidate_report.quality_pass_count,
        candidate_quality_trial_count=candidate_report.quality_count,
        candidate_request_count=candidate_report.request_count,
    )
    write_change_gate_result(gate, output_dir / "change-gate.json")

    runtime: dict[str, object] = {}
    if args.runtime_json:
        loaded = json.loads(Path(args.runtime_json).read_text(encoding="utf-8"))
        if isinstance(loaded, dict):
            runtime = loaded

    workload = experiment.get("workload") if isinstance(experiment.get("workload"), dict) else {}
    workload_sha256 = str(workload.get("sha256") or "")
    intervals = []
    for run_id in (baseline_run_id, candidate_run_id):
        payload_path = output_dir / f"{run_id}.sanitized-payloads.jsonl"
        if payload_path.is_file():
            intervals.append(
                execution_interval_from_standard_logging_payloads(
                    load_standard_logging_payloads(payload_path)
                )
            )
    earliest_start: str | None = None
    if intervals:
        merged_interval = merge_execution_intervals(intervals)
        earliest_start = merged_interval.earliest_start_utc
        runtime = {
            **runtime,
            "execution_interval": {
                "source": merged_interval.source,
                "start_field": merged_interval.start_field,
                "end_field": merged_interval.end_field,
                "earliest_start_utc": merged_interval.earliest_start_utc,
                "latest_end_utc": merged_interval.latest_end_utc,
                "payload_count": merged_interval.payload_count,
            },
        }
        interval_map = runtime.get("execution_interval")
        if isinstance(interval_map, dict):
            runtime = withdraw_invalid_captured_at(
                runtime,
                earliest_start_utc=str(interval_map["earliest_start_utc"]),
                latest_end_utc=str(interval_map["latest_end_utc"]),
                generated_at_utc=None,
            )
    try:
        pre_registration = classify_pre_registration(
            declared_status=str(experiment["status"]) if experiment.get("status") is not None else None,
            declared_locked_at_utc=(
                str(experiment["locked_at_utc"]) if experiment.get("locked_at_utc") is not None else None
            ),
            snapshot=snapshot,
            workload_sha256=workload_sha256,
            earliest_start_utc=earliest_start,
            require_spec_precedes_execution=bool(intervals),
        )
    except ExperimentProvenanceError as exc:
        print(f"experiment_spec_provenance_error={exc}")
        return 2

    payload = build_decision_payload(
        experiment=experiment,
        policy=policy,
        pairing_audit=pairing_audit,
        evidence=evidence,
        gate=gate,
        baseline_report=baseline_report,
        candidate_report=candidate_report,
        baseline_segments=baseline_segments,
        candidate_segments=candidate_segments,
        baseline_traces=baseline_traces,
        candidate_traces=candidate_traces,
        baseline_reconciliation=reconcile_run_costs(
            routes=baseline_routes,
            executions=baseline_traces,
        ),
        candidate_reconciliation=reconcile_run_costs(
            routes=candidate_routes,
            executions=candidate_traces,
        ),
        runtime=runtime,
        experiment_provenance=snapshot_as_dict(snapshot),
        pre_registration=pre_registration_as_dict(pre_registration),
    )
    write_decision_json(payload, output_dir / "decision.json")
    write_decision_markdown(payload, output_dir / "decision.md")
    print(
        " ".join(
            [
                f"decision={gate.decision.value}",
                f"matched_pairs={pairing_audit.matched_pair_count}",
                f"coverage={pairing_audit.coverage}",
                f"pass={gate.pass_count}",
                f"fail={gate.fail_count}",
                f"review={gate.review_count}",
                f"inconclusive={gate.inconclusive_count}",
                f"output_dir={output_dir}",
            ]
        )
    )
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
