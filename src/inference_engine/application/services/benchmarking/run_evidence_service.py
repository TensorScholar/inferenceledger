from __future__ import annotations

import json
from collections.abc import Sequence
from dataclasses import asdict, dataclass, replace
from pathlib import Path

from ....benchmarking.context_store import SQLiteBenchmarkContextStore
from ....benchmarking.harness import BenchmarkReport, summarize_traces, write_report
from ....benchmarking.segmentation import (
    BenchmarkRequestContext,
    SegmentEvidenceSummary,
    summarize_segments,
)
from ....benchmarking.sqlite_ledger import SQLiteBenchmarkLedger
from ....infrastructure.telemetry.request_log import RequestTrace, RouteTrace


@dataclass(frozen=True)
class PersistedBenchmarkRun:
    """Canonical stored evidence for one executed or imported benchmark arm."""

    report: BenchmarkReport
    segments: SegmentEvidenceSummary


def persist_benchmark_run(
    *,
    run_id: str,
    workload_path: Path,
    strategy: str,
    provider: str,
    model: str,
    ledger_path: Path,
    sqlite_ledger_path: Path,
    traces: Sequence[RequestTrace],
    request_contexts: Sequence[BenchmarkRequestContext],
    route_traces: Sequence[RouteTrace] = (),
    report_path: Path | None = None,
    segment_report_path: Path | None = None,
    additional_limitations: Sequence[str] = (),
) -> PersistedBenchmarkRun:
    """Persist one run through the authoritative pilot evidence boundary.

    Execution adapters and importers may obtain evidence differently, but they must hand the
    resulting traces, route traces, and immutable workload contexts to this service. The service
    owns run summarization, segment summarization, SQLite persistence, and optional deterministic
    report artifacts so those meanings cannot drift between adapters.
    """
    trace_list = list(traces)
    context_list = list(request_contexts)
    route_list = list(route_traces)
    _require_exact_context_trace_coverage(context_list, trace_list)

    report = summarize_traces(
        workload_path=workload_path,
        strategy=strategy,
        provider=provider,
        model=model,
        ledger_path=ledger_path,
        traces=trace_list,
        route_traces=route_list,
    )
    if additional_limitations:
        report = replace(
            report,
            limitations=[*report.limitations, *[str(item) for item in additional_limitations]],
        )

    segments = summarize_segments(
        request_contexts=context_list,
        traces=trace_list,
        routes=route_list,
    )

    if report_path is not None:
        write_report(report, report_path)
    if segment_report_path is not None:
        segment_report_path.parent.mkdir(parents=True, exist_ok=True)
        segment_report_path.write_text(
            json.dumps(asdict(segments), indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )

    SQLiteBenchmarkLedger(sqlite_ledger_path).record_run(
        run_id=run_id,
        report=report,
        traces=trace_list,
        route_traces=route_list,
    )
    SQLiteBenchmarkContextStore(sqlite_ledger_path).record_contexts(
        run_id=run_id,
        contexts=context_list,
    )
    return PersistedBenchmarkRun(report=report, segments=segments)


def _require_exact_context_trace_coverage(
    contexts: Sequence[BenchmarkRequestContext], traces: Sequence[RequestTrace]
) -> None:
    context_ids = [context.request_id for context in contexts]
    trace_ids = [trace.request_id for trace in traces]
    if len(context_ids) != len(set(context_ids)):
        raise ValueError("benchmark request contexts contain duplicate request_id values")
    if len(trace_ids) != len(set(trace_ids)):
        raise ValueError("benchmark traces contain duplicate request_id values")
    if len(context_ids) != len(trace_ids) or set(context_ids) != set(trace_ids):
        raise ValueError(
            "benchmark run persistence requires exact request-context/trace coverage; "
            f"context_only={sorted(set(context_ids) - set(trace_ids))}, "
            f"trace_only={sorted(set(trace_ids) - set(context_ids))}"
        )
