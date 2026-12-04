"""Deterministic InferenceLedger quickstart: receipts, reconciliation, contract gate.

Runs fully offline. No API keys, no network. Same input -> same output.
"""

from __future__ import annotations

import json
import tempfile
from datetime import date
from hashlib import sha256
from pathlib import Path
from typing import TYPE_CHECKING

from inference_engine.benchmarking.change_gate import ChangeGatePolicy, evaluate_change_gate
from inference_engine.benchmarking.harness import summarize_traces
from inference_engine.benchmarking.paired_comparison import compare_paired_runs
from inference_engine.benchmarking.reconciliation import reconcile_run_costs
from inference_engine.benchmarking.segmentation import BenchmarkRequestContext
from inference_engine.benchmarking.sqlite_ledger import SQLiteBenchmarkLedger
from inference_engine.domain.cost.pricing import PricingQuote
from inference_engine.domain.models.execution import (
    AttemptOutcome,
    CostEvidenceKind,
    ProviderAttempt,
)
from inference_engine.infrastructure.telemetry.request_log import RequestTrace, RouteTrace

if TYPE_CHECKING:
    from inference_engine.benchmarking.change_gate import ChangeGateResult
    from inference_engine.benchmarking.harness import BenchmarkReport
    from inference_engine.benchmarking.reconciliation import RunCostReconciliation

ITEM_COUNT = 100
CRITICAL_COUNT = 20
RETRY_ITEM_IDS = frozenset({7, 13, 21, 34})

BASE_MODEL = "gpt-4o-mini"
CAND_MODEL = "gpt-4o"
BASE_COST_USD = 0.00015
CAND_COST_USD = 0.00045
RETRIED_FAILED_ATTEMPT_COST_USD = 0.00002


def _attempt(
    *,
    index: int,
    model: str,
    cost_usd: float,
    outcome: AttemptOutcome,
    prompt_tokens: int,
    completion_tokens: int,
    error_type: str | None = None,
) -> ProviderAttempt:
    return ProviderAttempt(
        attempt_index=index,
        provider="openai",
        model=model,
        outcome=outcome,
        latency_ms=120 if outcome is AttemptOutcome.FAILED else 780,
        prompt_tokens=prompt_tokens,
        completion_tokens=completion_tokens,
        total_tokens=prompt_tokens + completion_tokens,
        cached_tokens=0,
        calculated_cost_usd=cost_usd,
        cost_evidence=CostEvidenceKind.CALCULATED_FROM_USAGE,
        pricing_table_version="pricing-2026-09",
        pricing_record_id=f"openai:{model}:2026-09-01",
        pricing_observed_at="2026-09-01",
        pricing_source_url="https://platform.openai.com/docs/pricing",
        error_type=error_type,
        status_code=500 if error_type else None,
    )


def _baseline_latency_ms(index: int) -> int:
    return 700 + (index % 5) * 20


def _candidate_latency_ms(index: int, *, retried: bool) -> int:
    # Candidate is a little faster per attempt; retried requests pay the failed attempt too.
    latency = _baseline_latency_ms(index) - 10 + (index % 3) * 4
    return latency + 120 if retried else latency


def make_traces(*, run_id: str, model: str, cost_usd: float, retried: bool) -> list[RequestTrace]:
    """Build one replayable run over the shared workload.

    `retried=True` reproduces the same provider retry on the same workload items, so the
    baseline and candidate runs stay paired by immutable workload item identity.
    """
    traces: list[RequestTrace] = []
    for index in range(1, ITEM_COUNT + 1):
        item_id = f"item-{index:04d}"
        index_retried = retried and index in RETRY_ITEM_IDS
        attempts: tuple[ProviderAttempt, ...] = (
            _attempt(
                index=1,
                model=model,
                cost_usd=RETRIED_FAILED_ATTEMPT_COST_USD,
                outcome=AttemptOutcome.FAILED,
                prompt_tokens=64,
                completion_tokens=0,
                error_type="provider_error",
            ),
        ) if index_retried else ()
        attempts += (
            _attempt(
                index=len(attempts) + 1,
                model=model,
                cost_usd=cost_usd,
                outcome=AttemptOutcome.SUCCEEDED,
                prompt_tokens=210,
                completion_tokens=45,
            ),
        )
        total_cost = sum(attempt.calculated_cost_usd or 0.0 for attempt in attempts)
        traces.append(
            RequestTrace(
                request_id=f"{run_id}-{item_id}",
                provider="openai",
                model=model,
                latency_ms=_candidate_latency_ms(index, retried=index_retried)
                if retried
                else _baseline_latency_ms(index),
                prompt_tokens=274 if index_retried else 210,
                completion_tokens=45,
                total_tokens=319 if index_retried else 255,
                estimated_cost_usd=total_cost,
                pricing_table_version="pricing-2026-09",
                cache_hit=None,
                error_type=None,
                error_message=None,
                timestamp=f"2026-09-01T00:{index:02d}:00Z",
                quality_passed=True,
                quality_score=1.0,
                quality_reason="expected_answer_present",
                eval_type="simple_contains",
                provider_attempt_count=len(attempts),
                provider_retry_count=max(len(attempts) - 1, 0),
                cost_evidence_complete=True,
                provider_attempts=attempts,
            )
        )
    return traces


def make_contexts(run_id: str) -> list[BenchmarkRequestContext]:
    return [
        BenchmarkRequestContext(
            request_id=f"{run_id}-item-{index:04d}",
            workload_item_id=f"item-{index:04d}",
            tags=(("tier", "critical" if index <= CRITICAL_COUNT else "standard"),),
        )
        for index in range(1, ITEM_COUNT + 1)
    ]


def write_workload(path: Path) -> str:
    """Write the replayable workload once; its SHA-256 is the workload identity."""
    path.parent.mkdir(parents=True, exist_ok=True)
    lines = [
        json.dumps(
            {
                "id": f"item-{index:04d}",
                "prompt": f"Summarize inference-change assurance in one sentence ({index}).",
                "tags": {"tier": "critical" if index <= CRITICAL_COUNT else "standard"},
                "eval": {"type": "simple_contains", "expected": "evidence"},
            },
            sort_keys=True,
        )
        for index in range(1, ITEM_COUNT + 1)
    ]
    path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return sha256(path.read_bytes()).hexdigest()


def make_report(workload_path: Path, traces: list[RequestTrace], model: str) -> BenchmarkReport:
    return summarize_traces(
        workload_path=workload_path,
        strategy="direct",
        provider="openai",
        model=model,
        ledger_path=workload_path.parent / "ledger.sqlite3",
        traces=traces,
    )


def make_routes(traces: list[RequestTrace]) -> list[RouteTrace]:
    """Route-side estimates written before execution, priced from the baseline rate card."""
    quote = PricingQuote(
        amount_usd=BASE_COST_USD,
        provider="openai",
        model=CAND_MODEL,
        input_tokens=210,
        output_tokens=45,
        cached_input_tokens=0,
        input_per_million=0.5,
        output_per_million=1.0,
        cached_input_per_million=None,
        pricing_record_id=f"openai:{CAND_MODEL}:2026-09-01",
        pricing_table_version="pricing-2026-09",
        pricing_observed_at=date(2026, 9, 1),
        pricing_source_url="https://platform.openai.com/docs/pricing",
    )
    return [
        RouteTrace(
            request_id=trace.request_id,
            strategy="direct",
            selected_model=trace.model,
            estimated_cost_usd=quote.amount_usd,
            estimated_latency_ms=780,
            decision_reason="selected_model",
            considered_models=[trace.model],
            fallback_models=[],
            max_estimated_cost_usd=0.00030,
            budget_violation=False,
            budget_violation_reason=None,
            timestamp=trace.timestamp,
            cost_evidence_complete=True,
            cost_quote=quote,
        )
        for trace in traces
    ]


def main() -> None:
    with tempfile.TemporaryDirectory(prefix="inferenceledger-") as tmp:
        root = Path(tmp)
        workload_path = root / "workload.jsonl"
        workload_sha256 = write_workload(workload_path)
        ledger = SQLiteBenchmarkLedger(root / "ledger.sqlite3")

        baseline_traces = make_traces(
            run_id="run-baseline", model=BASE_MODEL, cost_usd=BASE_COST_USD, retried=False
        )
        candidate_traces = make_traces(
            run_id="run-candidate", model=CAND_MODEL, cost_usd=CAND_COST_USD, retried=True
        )
        baseline_report = make_report(workload_path, baseline_traces, BASE_MODEL)
        candidate_report = make_report(workload_path, candidate_traces, CAND_MODEL)

        # (1) Receipts: every request is persisted with its attempt chain and cost evidence.
        ledger.record_run(run_id="run-baseline", report=baseline_report, traces=baseline_traces)
        ledger.record_run(run_id="run-candidate", report=candidate_report, traces=candidate_traces)

        # (2) Billing reconciliation: route-side estimate vs observed execution chain.
        reconciliation = reconcile_run_costs(
            routes=make_routes(candidate_traces), executions=candidate_traces
        )

        # (3) Contract gate: predeclared margins, each required independently.
        policy = ChangeGatePolicy(
            max_mean_cost_delta_usd=0.0,
            max_failure_harm_rate=0.05,
            max_mean_successful_latency_delta_ms=5.0,
            max_accepted_outcome_harm_rate=0.05,
            minimum_candidate_accepted_outcome_rate=0.95,
        )
        evidence = compare_paired_runs(
            baseline_run_id="run-baseline",
            candidate_run_id="run-candidate",
            baseline_report=baseline_report,
            candidate_report=candidate_report,
            baseline_contexts=make_contexts("run-baseline"),
            candidate_contexts=make_contexts("run-candidate"),
            baseline_traces=baseline_traces,
            candidate_traces=candidate_traces,
        )
        result = evaluate_change_gate(
            evidence=evidence,
            policy=policy,
            candidate_quality_pass_count=sum(1 for t in candidate_traces if t.quality_passed),
            candidate_quality_trial_count=len(candidate_traces),
            candidate_request_count=len(candidate_traces),
        )

        render(ledger, workload_sha256, reconciliation, result)


def render(
    ledger: SQLiteBenchmarkLedger,
    workload_sha256: str,
    reconciliation: RunCostReconciliation,
    result: ChangeGateResult,
) -> None:
    print("=== InferenceLedger quickstart (offline, deterministic) ===")
    print(f"workload sha256: {workload_sha256[:16]}...  items: {ITEM_COUNT}")
    print()
    print("[1] receipts")
    for run_id in ("run-baseline", "run-candidate"):
        usage = ledger.get_provider_usage_summary(run_id)
        model = next(iter(usage.cost_by_model))
        cost = "unknown" if usage.estimated_cost_usd is None else f"{usage.estimated_cost_usd:.6f}"
        print(
            f"  {run_id}  model={model} requests={usage.request_count} "
            f"success={usage.success_count} failure={usage.failure_count} "
            f"tokens={usage.total_tokens} est_cost_usd={cost} "
            f"cost_complete={usage.cost_evidence_complete} "
            f"attempts={usage.provider_attempt_count} retries={usage.provider_retry_count}"
        )
    print()
    print("[2] billing reconciliation (route estimate vs observed execution chain)")
    print(
        f"  comparable={reconciliation.comparable_request_count}/{reconciliation.request_count} "
        f"route_estimated_usd={reconciliation.comparable_route_estimated_cost_usd:.6f} "
        f"observed_usd={reconciliation.comparable_observed_execution_cost_usd:.6f} "
        f"delta_percent={reconciliation.comparable_cost_delta_percent:+.1f}"
    )
    print(
        f"  mean_abs_deviation_usd={reconciliation.mean_absolute_cost_deviation_usd:.6f} "
        f"underestimated_rate={reconciliation.underestimation_rate:.2f} "
        f"cost_incomplete={reconciliation.execution_cost_incomplete_count} "
        f"non_final_attempt_usd={reconciliation.non_final_attempt_cost_usd:.6f}"
    )
    print()
    print("[3] contract gate (predeclared margins are non-compensatory)")
    for check in result.checks:
        observed = "n/a" if check.observed_value is None else f"{check.observed_value:+.6f}"
        threshold = "n/a" if check.threshold is None else f"{check.threshold:.6f}"
        print(
            f"  {check.status.value:<13} {check.check_id:<42} observed={observed} "
            f"threshold={threshold}"
        )
    print(
        f"  -> decision={result.decision.value} "
        f"(pass={result.pass_count} fail={result.fail_count} "
        f"review={result.review_count} inconclusive={result.inconclusive_count})"
    )


if __name__ == "__main__":
    main()
