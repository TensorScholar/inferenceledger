from __future__ import annotations

from pathlib import Path
import re


def replace_once(path: str, old: str, new: str) -> None:
    file_path = Path(path)
    text = file_path.read_text(encoding="utf-8")
    count = text.count(old)
    if count != 1:
        raise RuntimeError(f"expected exactly one match in {path}, found {count}: {old[:80]!r}")
    file_path.write_text(text.replace(old, new, 1), encoding="utf-8")


def regex_replace_once(path: str, pattern: str, replacement: str) -> None:
    file_path = Path(path)
    text = file_path.read_text(encoding="utf-8")
    updated, count = re.subn(pattern, replacement, text, count=1, flags=re.DOTALL)
    if count != 1:
        raise RuntimeError(f"expected exactly one regex match in {path}, found {count}")
    file_path.write_text(updated, encoding="utf-8")


# Domain invariant: monetary evidence can never be NaN/inf.
replace_once(
    "src/inference_engine/domain/models/execution.py",
    "from enum import StrEnum\n",
    "from enum import StrEnum\nfrom math import isfinite\n",
)
replace_once(
    "src/inference_engine/domain/models/execution.py",
    "        if self.calculated_cost_usd is not None and self.calculated_cost_usd < 0:\n            raise ValueError(\"calculated_cost_usd must be non-negative when present\")\n        if self.reported_cost_usd is not None and self.reported_cost_usd < 0:\n            raise ValueError(\"reported_cost_usd must be non-negative when present\")\n",
    "        if self.calculated_cost_usd is not None and not isfinite(self.calculated_cost_usd):\n            raise ValueError(\"calculated_cost_usd must be finite when present\")\n        if self.calculated_cost_usd is not None and self.calculated_cost_usd < 0:\n            raise ValueError(\"calculated_cost_usd must be non-negative when present\")\n        if self.reported_cost_usd is not None and not isfinite(self.reported_cost_usd):\n            raise ValueError(\"reported_cost_usd must be finite when present\")\n        if self.reported_cost_usd is not None and self.reported_cost_usd < 0:\n            raise ValueError(\"reported_cost_usd must be non-negative when present\")\n",
)

# Reconciliation must use the canonical known monetary abstraction, regardless of cost origin.
replace_once(
    "src/inference_engine/benchmarking/reconciliation.py",
    "        return final_attempt.calculated_cost_usd\n",
    "        return final_attempt.cost_usd\n",
)

# SQLite persistence: preserve both calculated and external-reported provenance and fail closed.
sqlite_path = "src/inference_engine/benchmarking/sqlite_ledger.py"
replace_once(sqlite_path, "from pathlib import Path\n", "from pathlib import Path\nfrom math import isfinite\n")
replace_once(
    sqlite_path,
    "    normalized, _ = _normalize_attempt_pricing_provenance(raw)\n",
    "    normalized, _ = _normalize_attempt_cost_provenance(raw)\n",
)
replace_once(
    sqlite_path,
    "        calculated_cost_usd=_optional_float(normalized.get(\"calculated_cost_usd\")),\n        cost_evidence=CostEvidenceKind(\n",
    "        calculated_cost_usd=_optional_float(normalized.get(\"calculated_cost_usd\")),\n        reported_cost_usd=_optional_float(normalized.get(\"reported_cost_usd\")),\n        cost_evidence=CostEvidenceKind(\n",
)
replace_once(
    sqlite_path,
    "        pricing_source_url=_optional_str(normalized.get(\"pricing_source_url\")),\n        error_type=_optional_str(normalized.get(\"error_type\")),\n",
    "        pricing_source_url=_optional_str(normalized.get(\"pricing_source_url\")),\n        cost_source=_optional_str(normalized.get(\"cost_source\")),\n        cost_source_record_id=_optional_str(normalized.get(\"cost_source_record_id\")),\n        error_type=_optional_str(normalized.get(\"error_type\")),\n",
)
regex_replace_once(
    sqlite_path,
    r"def _normalize_attempt_pricing_provenance\(raw: dict\[str, Any\]\) -> tuple\[dict\[str, Any\], bool\]:.*?\n\n\ndef _downgrade_ambiguous_legacy_costs",
    '''def _normalize_attempt_cost_provenance(raw: dict[str, Any]) -> tuple[dict[str, Any], bool]:
    normalized = dict(raw)
    try:
        cost_evidence = CostEvidenceKind(
            str(normalized.get("cost_evidence", CostEvidenceKind.UNKNOWN.value))
        )
    except ValueError:
        cost_evidence = CostEvidenceKind.UNKNOWN
        malformed_kind = True
    else:
        malformed_kind = False

    calculated_cost_usd = _optional_float(normalized.get("calculated_cost_usd"))
    reported_cost_usd = _optional_float(normalized.get("reported_cost_usd"))
    pricing_provenance = tuple(
        _optional_str(normalized.get(field))
        for field in (
            "pricing_table_version",
            "pricing_record_id",
            "pricing_observed_at",
            "pricing_source_url",
        )
    )
    external_provenance = tuple(
        _optional_str(normalized.get(field))
        for field in ("cost_source", "cost_source_record_id")
    )

    malformed_calculated = cost_evidence == CostEvidenceKind.CALCULATED_FROM_USAGE and (
        calculated_cost_usd is None
        or not isfinite(calculated_cost_usd)
        or reported_cost_usd is not None
        or any(value is None or not value.strip() for value in pricing_provenance)
        or any(value is not None for value in external_provenance)
    )
    malformed_reported = cost_evidence == CostEvidenceKind.REPORTED_BY_EXECUTION_STACK and (
        reported_cost_usd is None
        or not isfinite(reported_cost_usd)
        or calculated_cost_usd is not None
        or any(value is not None for value in pricing_provenance)
        or any(value is None or not value.strip() for value in external_provenance)
    )
    malformed_unknown = cost_evidence == CostEvidenceKind.UNKNOWN and (
        calculated_cost_usd is not None
        or reported_cost_usd is not None
        or any(value is not None for value in pricing_provenance)
        or any(value is not None for value in external_provenance)
    )
    malformed = malformed_kind or malformed_calculated or malformed_reported or malformed_unknown
    if not malformed:
        return normalized, False

    normalized["calculated_cost_usd"] = None
    normalized["reported_cost_usd"] = None
    normalized["cost_evidence"] = CostEvidenceKind.UNKNOWN.value
    normalized["pricing_table_version"] = None
    normalized["pricing_record_id"] = None
    normalized["pricing_observed_at"] = None
    normalized["pricing_source_url"] = None
    normalized["cost_source"] = None
    normalized["cost_source_record_id"] = None
    return normalized, True


def _downgrade_ambiguous_legacy_costs''',
)
replace_once(
    sqlite_path,
    "            normalized, attempt_changed = _normalize_attempt_pricing_provenance(raw_attempt)\n",
    "            normalized, attempt_changed = _normalize_attempt_cost_provenance(raw_attempt)\n",
)
Path(sqlite_path).write_text(
    Path(sqlite_path).read_text(encoding="utf-8").replace(
        "_downgrade_legacy_attempt_provenance", "_normalize_stored_attempt_provenance"
    ),
    encoding="utf-8",
)

# Keep the external evidence document aligned with the inspected current LiteLLM source semantics.
doc_path = "docs/07_LITELLM_EXTERNAL_EVIDENCE.md"
replace_once(
    doc_path,
    "- https://github.com/BerriAI/litellm/blob/728d0953af94c29959232032c0646bf13f87cfaf/litellm/types/utils.py\n\nLiteLLM's own router tests also document that retries, failovers, and fallbacks of one request share one `litellm_call_id`. That call id is therefore the execution-chain boundary used by this adapter; `trace_id` alone is deliberately not sufficient because it can span multiple LLM calls.\n",
    "- https://github.com/BerriAI/litellm/blob/5f2b4d27d712847c0f4fef5333f24848983686f5/litellm/types/utils.py\n\nAt the inspected LiteLLM default-branch head, `StandardLoggingPayload.trace_id` is documented as the correlation id spanning multiple LLM calls that belong to one overall request, including retry/fallback flows. `litellm_call_id` remains separate call metadata and is not assumed to remain stable across every attempt. The adapter therefore groups on one shared `trace_id`, then rejects structurally ambiguous traces rather than interpreting every trace as a simple retry chain.\n",
)
replace_once(
    doc_path,
    "2. one non-empty `litellm_call_id` shared by all records in an imported execution;\n3. one shared non-empty `trace_id` for that call;\n4. unique source record ids;\n5. non-empty provider and model identity on every attempt;\n6. valid success/failure status;\n7. finite non-negative timing, token, and monetary values;\n8. `total_tokens >= prompt_tokens + completion_tokens`;\n9. chronological attempt indexing derived from observed timestamps, never inferred retry counters.\n",
    "2. one shared non-empty `trace_id` for the imported execution evidence;\n3. unique source record ids;\n4. non-empty provider and model identity on every attempt;\n5. valid success/failure status;\n6. finite non-negative timing, token, and monetary values;\n7. `total_tokens >= prompt_tokens + completion_tokens`;\n8. chronological attempt indexing derived from observed timestamps, never inferred retry counters;\n9. at most one terminal success, with no later records after that success.\n",
)
replace_once(
    doc_path,
    "- retry/fallback amplification can be derived from the observed chain after reconciliation wiring is complete.\n",
    "- retry/fallback amplification can be derived from the observed chain using the canonical known attempt cost, including external-reported cost.\n",
)

# Adversarial tests for the end-to-end external evidence path.
Path("tests/unit/test_litellm_external_persistence.py").write_text(
    '''from __future__ import annotations

import json
import sqlite3
from datetime import date

import pytest

from inference_engine.benchmarking.harness import summarize_traces
from inference_engine.benchmarking.reconciliation import (
    ReconciliationStatus,
    reconcile_request_cost,
)
from inference_engine.benchmarking.sqlite_ledger import SQLiteBenchmarkLedger
from inference_engine.domain.cost.pricing import PricingQuote
from inference_engine.domain.models.execution import CostEvidenceKind, ProviderAttempt
from inference_engine.infrastructure.importers.litellm import (
    LITELLM_STANDARD_LOGGING_SOURCE,
    import_litellm_standard_logging_chain,
)
from inference_engine.infrastructure.telemetry.request_log import RouteTrace


def _payload(
    *,
    record_id: str = "record-1",
    trace_id: str = "trace-1",
    call_id: str = "call-1",
    provider: str = "openai",
    model: str = "model-a",
    status: str = "success",
    start_time: float = 100.0,
    end_time: float = 100.2,
    response_time: float = 0.2,
    response_cost: float | None = 0.0012,
    prompt_tokens: int = 100,
    completion_tokens: int = 20,
    total_tokens: int = 120,
    error_information: object = None,
) -> dict[str, object]:
    return {
        "id": record_id,
        "trace_id": trace_id,
        "litellm_call_id": call_id,
        "custom_llm_provider": provider,
        "model": model,
        "status": status,
        "startTime": start_time,
        "endTime": end_time,
        "response_time": response_time,
        "prompt_tokens": prompt_tokens,
        "completion_tokens": completion_tokens,
        "total_tokens": total_tokens,
        "response_cost": response_cost,
        "response_cost_failure_debug_info": None,
        "cache_hit": False,
        "error_information": error_information,
        "error_str": None,
    }


def _route() -> RouteTrace:
    observed_at = date(2026, 9, 7)
    quote = PricingQuote(
        amount_usd=0.001,
        provider="openai",
        model="model-a",
        input_tokens=1_000,
        output_tokens=0,
        cached_input_tokens=0,
        input_per_million=1.0,
        output_per_million=1.0,
        cached_input_per_million=None,
        pricing_record_id=f"openai:model-a:{observed_at.isoformat()}",
        pricing_table_version="test-route-v1",
        pricing_observed_at=observed_at,
        pricing_source_url="https://pricing.example/model-a",
    )
    return RouteTrace(
        request_id="trace-1",
        strategy="policy",
        selected_model="model-a",
        estimated_cost_usd=quote.amount_usd,
        estimated_latency_ms=250,
        decision_reason="test",
        considered_models=["model-a"],
        fallback_models=["model-b"],
        max_estimated_cost_usd=None,
        budget_violation=False,
        budget_violation_reason=None,
        timestamp="2026-09-07T00:00:00+00:00",
        cost_evidence_complete=True,
        cost_quote=quote,
    )


def _record(ledger: SQLiteBenchmarkLedger, tmp_path, trace, route: RouteTrace | None = None) -> None:
    routes = [route] if route is not None else []
    report = summarize_traces(
        workload_path=tmp_path / "workload.jsonl",
        strategy="policy",
        provider=trace.provider,
        model=trace.model,
        ledger_path=tmp_path / "ledger.jsonl",
        traces=[trace],
        route_traces=routes,
    )
    ledger.record_run(run_id="run-1", report=report, traces=[trace], route_traces=routes)


def test_sqlite_round_trip_preserves_external_reported_cost_provenance(tmp_path) -> None:
    trace = import_litellm_standard_logging_chain([_payload()])
    ledger = SQLiteBenchmarkLedger(tmp_path / "ledger.sqlite3")
    _record(ledger, tmp_path, trace)

    restored = ledger.get_traces("run-1")[0]
    usage = ledger.get_provider_usage("run-1")[0]

    assert restored == trace
    assert usage.provider_attempts == trace.provider_attempts
    attempt = restored.provider_attempts[0]
    assert attempt.cost_evidence == CostEvidenceKind.REPORTED_BY_EXECUTION_STACK
    assert attempt.reported_cost_usd == pytest.approx(0.0012)
    assert attempt.calculated_cost_usd is None
    assert attempt.cost_source == LITELLM_STANDARD_LOGGING_SOURCE
    assert attempt.cost_source_record_id == "record-1"


def test_sqlite_round_trip_preserves_true_external_zero(tmp_path) -> None:
    trace = import_litellm_standard_logging_chain([_payload(response_cost=0.0)])
    ledger = SQLiteBenchmarkLedger(tmp_path / "ledger.sqlite3")
    _record(ledger, tmp_path, trace)

    restored = ledger.get_traces("run-1")[0]

    assert restored.cost_evidence_complete is True
    assert restored.estimated_cost_usd == 0.0
    assert restored.provider_attempts[0].reported_cost_usd == 0.0
    assert restored.provider_attempts[0].cost_is_known is True


def test_sqlite_tampered_external_provenance_downgrades_to_unknown(tmp_path) -> None:
    trace = import_litellm_standard_logging_chain([_payload()])
    path = tmp_path / "ledger.sqlite3"
    ledger = SQLiteBenchmarkLedger(path)
    _record(ledger, tmp_path, trace)

    with sqlite3.connect(path) as connection:
        raw_json = connection.execute(
            "SELECT provider_attempts_json FROM benchmark_traces WHERE run_id = 'run-1'"
        ).fetchone()[0]
        attempts = json.loads(raw_json)
        attempts[0]["cost_source_record_id"] = None
        tampered = json.dumps(attempts, sort_keys=True)
        for table in ("benchmark_traces", "benchmark_provider_usage"):
            connection.execute(
                f"""
                UPDATE {table}
                SET provider_attempts_json = ?, estimated_cost_usd = 0.0012,
                    cost_evidence_complete = 1
                WHERE run_id = 'run-1'
                """,
                (tampered,),
            )

    report = ledger.get_report("run-1")
    restored = ledger.get_traces("run-1")[0]
    usage = ledger.get_provider_usage("run-1")[0]

    assert report.cost_evidence_complete is False
    assert report.estimated_cost_usd is None
    assert restored.cost_evidence_complete is False
    assert restored.estimated_cost_usd is None
    assert usage.cost_evidence_complete is False
    assert usage.estimated_cost_usd is None
    for attempt in (restored.provider_attempts[0], usage.provider_attempts[0]):
        assert attempt.cost_evidence == CostEvidenceKind.UNKNOWN
        assert attempt.reported_cost_usd is None
        assert attempt.cost_source is None
        assert attempt.cost_source_record_id is None


def test_sqlite_restored_reported_cost_drives_retry_amplification_reconciliation(tmp_path) -> None:
    failed = _payload(
        record_id="failed-leg",
        call_id="call-a",
        provider="openai",
        model="model-a",
        status="failure",
        start_time=100.0,
        end_time=100.2,
        response_time=0.2,
        response_cost=0.0004,
        completion_tokens=0,
        total_tokens=100,
        error_information={
            "error_class": "RateLimitError",
            "error_message": "rate limited",
            "error_code": 429,
        },
    )
    succeeded = _payload(
        record_id="success-leg",
        call_id="call-b",
        provider="anthropic",
        model="model-b",
        start_time=100.3,
        end_time=100.7,
        response_time=0.4,
        response_cost=0.0016,
        prompt_tokens=105,
        completion_tokens=25,
        total_tokens=130,
    )
    trace = import_litellm_standard_logging_chain([failed, succeeded])
    route = _route()
    ledger = SQLiteBenchmarkLedger(tmp_path / "ledger.sqlite3")
    _record(ledger, tmp_path, trace, route)

    restored_trace = ledger.get_traces("run-1")[0]
    restored_route = ledger.get_routes("run-1")[0]
    result = reconcile_request_cost(route=restored_route, execution=restored_trace)

    assert result.status == ReconciliationStatus.COMPARABLE_SUCCESS
    assert result.observed_execution_cost_usd == pytest.approx(0.002)
    assert result.successful_final_attempt_cost_usd == pytest.approx(0.0016)
    assert result.non_final_attempt_cost_usd == pytest.approx(0.0004)
    assert result.retry_amplification_ratio == pytest.approx(1.25)
    assert result.execution_path == ("openai/model-a", "anthropic/model-b")
    assert result.execution_path_diverged is True


def test_provider_attempt_rejects_non_finite_external_amount() -> None:
    with pytest.raises(ValueError, match="reported_cost_usd must be finite"):
        ProviderAttempt(
            attempt_index=1,
            provider="openai",
            model="model-a",
            outcome="succeeded",  # type: ignore[arg-type]
            latency_ms=1,
            reported_cost_usd=float("nan"),
            cost_evidence=CostEvidenceKind.REPORTED_BY_EXECUTION_STACK,
            cost_source="litellm",
            cost_source_record_id="record-1",
        )
''',
    encoding="utf-8",
)

# Canonical project-management control plane.
Path("docs/PROGRESS_TRACKER.md").write_text(
    '''# InferenceLedger Progress Tracker

> Canonical project-management state. Repository code/history remains authoritative for code state. Percentages are planning estimates, not measurements.

## Current control state

- **Overall project status:** IN_PROGRESS
- **Current verified main SHA:** `e36b86a4f39ffb80bf8ea89607fc00cd2e2bfbce`
- **Current active branch:** `feature/litellm-standard-log-ingest`
- **Current PR:** `#14 — Ingest LiteLLM StandardLoggingPayload as external execution evidence`
- **Current engineering phase:** External-stack integration — LiteLLM evidence ingestion
- **Local/GitHub divergence:** `UNKNOWN` — no legitimate local workspace access verified in this chat
- **Next critical action:** finish PR #14 validation, merge only if CI + adversarial review are clean, then start a real LiteLLM telemetry pilot

## Readiness dimensions

| Dimension | Status | Planning estimate | Evidence level | Remaining work |
| --- | --- | ---: | --- | --- |
| Engineering core | ENGINEERING_VERIFIED | ~85% | Strong internal tests/CI through PR #13 | Finish external persistence/reconciliation slice; later cleanup/release work |
| Evidence/economic correctness | ENGINEERING_VERIFIED | ~90% | Attempt provenance, canonical pricing, reconciliation, fail-closed unknown cost | External billing/provider comparison |
| Statistics/change decision | ENGINEERING_VERIFIED | ~90% | Paired evidence + non-compensatory gate | More sparse-binary/non-inferiority/tail research |
| External-stack validation | IN_PROGRESS | ~60% | LiteLLM adapter + adversarial tests; real telemetry not yet validated | Merge PR #14; real telemetry pilot |
| Product readiness / sellable MVP | IN_PROGRESS | ~65% | Product thesis + decision evidence components | Real migration artifact, completeness contract, CI gate, docs |
| External validity | IN_PROGRESS | ~20% | Upstream source semantics inspected; no real provider/billing pilot yet | Real telemetry + provider/billing comparison + migration experiment |
| Commercial validation | NOT_STARTED | ~15% | No buyer/pilot evidence | Problem interviews and real pilot customer |
| Overall validated-product path | IN_PROGRESS | ~70% | Planning estimate only | External + commercial evidence dominate remaining uncertainty |

## Milestones

| Phase / milestone | Status | Progress | Evidence level | Relevant PR / commit | Remaining work / blockers | Next critical action |
| --- | --- | ---: | --- | --- | --- | --- |
| Provider-attempt evidence | ENGINEERING_VERIFIED | 100% | Internal engineering | merged before PR #8 | External billing validity not implied | Preserve invariant |
| Provider-aware pricing provenance / single authority | ENGINEERING_VERIFIED | 100% | Internal engineering | merged before PR #8 | Invoice accuracy unvalidated | Provider-cost validation pilot |
| Route cost provenance | ENGINEERING_VERIFIED | 100% | Internal engineering | PR #8 | None in current slice | Preserve provenance |
| Estimate vs observed reconciliation | ENGINEERING_VERIFIED | 100% | Internal engineering | PR #9 | External-reported final-attempt path being hardened in PR #14 | Validate reported-cost retry amplification |
| Segment-aware evidence | ENGINEERING_VERIFIED | 100% | Internal engineering | PR #10 | Real workload validation | Real migration experiment |
| Workload-paired statistics | ENGINEERING_VERIFIED | 100% | Internal engineering | PR #11 | Tail/non-inferiority extensions | Research only when needed |
| Non-compensatory change gate | ENGINEERING_VERIFIED | 100% | Internal engineering | PR #12 | Real migration validation | Real migration experiment |
| Generic external-reported cost contract | ENGINEERING_VERIFIED | 100% | Internal engineering | PR #13 / `e36b86a4...` | External source validation | LiteLLM integration |
| LiteLLM StandardLoggingPayload ingestion | IN_PROGRESS | ~90% | Engineering validation | PR #14 | SQLite round-trip, reported-cost reconciliation, final CI/adversarial review | Complete and merge PR #14 only if fully green |
| Real LiteLLM telemetry pilot | NOT_STARTED | 0% | INSUFFICIENT EVIDENCE / INCONCLUSIVE | — | Requires real telemetry | Start after PR #14 merge |
| Provider / invoice cost validation | NOT_STARTED | 0% | INSUFFICIENT EVIDENCE / INCONCLUSIVE | — | Requires raw provider/billing evidence | Compare reported/reconstructed/billed amounts |
| Real migration experiment | NOT_STARTED | 0% | INSUFFICIENT EVIDENCE / INCONCLUSIVE | — | Requires versioned real workload | Produce first defensible change decision bundle |
| Commercial validation | NOT_STARTED | ~15% | INSUFFICIENT EVIDENCE / INCONCLUSIVE | — | No pilot customer/buyer evidence | Conduct buyer discovery after first real evidence artifact |

## Current blockers / uncertainty

1. **External validity:** no real LiteLLM telemetry has yet been ingested and audited end-to-end.
2. **Invoice validity:** execution-stack-reported cost is not provider invoice evidence.
3. **Commercial validity:** no real buyer/pilot evidence; any commercial-readiness claim remains **INSUFFICIENT EVIDENCE / INCONCLUSIVE**.
4. **Local sync:** `UNKNOWN`; do not claim local workspace is synchronized until explicitly verified.

## Product boundary guardrail

InferenceLedger remains an evidence system for deciding whether an inference change is financially, statistically, and operationally safe. The internal router/executor is reference substrate, not the commercial moat. Do not prioritize generic gateway/dashboard/platform feature creep before external evidence → real migration → trustworthy decision → buyer value is proven.
''',
    encoding="utf-8",
)
