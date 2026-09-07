from __future__ import annotations

from pathlib import Path


def replace_once(path: str, old: str, new: str) -> None:
    file_path = Path(path)
    text = file_path.read_text(encoding="utf-8")
    count = text.count(old)
    if count != 1:
        raise RuntimeError(f"expected one match in {path}, found {count}: {old[:100]!r}")
    file_path.write_text(text.replace(old, new, 1), encoding="utf-8")


importer = "src/inference_engine/infrastructure/importers/litellm.py"
replace_once(
    importer,
    "    ordered = sorted(records, key=lambda record: (record.start_time, record.end_time, record.record_id))\n    successful = [record for record in ordered if record.outcome == AttemptOutcome.SUCCEEDED]\n",
    "    ordered = sorted(records, key=lambda record: (record.start_time, record.end_time, record.record_id))\n    for previous, current in zip(ordered, ordered[1:]):\n        if current.start_time <= previous.start_time:\n            raise LiteLLMImportError(\n                \"LiteLLM trace has ambiguous attempt ordering because multiple records share the same start time\"\n            )\n        if current.start_time < previous.end_time:\n            raise LiteLLMImportError(\n                \"LiteLLM trace contains overlapping LLM records and is not an unambiguous retry/fallback chain\"\n            )\n\n    successful = [record for record in ordered if record.outcome == AttemptOutcome.SUCCEEDED]\n",
)

sqlite_path = "src/inference_engine/benchmarking/sqlite_ledger.py"
replace_once(
    sqlite_path,
    "        calculated_cost_usd is None\n        or not isfinite(calculated_cost_usd)\n        or reported_cost_usd is not None\n",
    "        calculated_cost_usd is None\n        or not isfinite(calculated_cost_usd)\n        or calculated_cost_usd < 0\n        or reported_cost_usd is not None\n",
)
replace_once(
    sqlite_path,
    "        reported_cost_usd is None\n        or not isfinite(reported_cost_usd)\n        or calculated_cost_usd is not None\n",
    "        reported_cost_usd is None\n        or not isfinite(reported_cost_usd)\n        or reported_cost_usd < 0\n        or calculated_cost_usd is not None\n",
)
replace_once(
    sqlite_path,
    "        f\"SELECT rowid, provider_attempts_json FROM {table_name} WHERE provider_attempts_json != '[]'\"\n",
    "        f\"SELECT rowid, provider_attempts_json, estimated_cost_usd, cost_evidence_complete \"\n        f\"FROM {table_name} WHERE provider_attempts_json != '[]'\"\n",
)
replace_once(
    sqlite_path,
    "            normalized_attempts.append(normalized)\n            changed = changed or attempt_changed\n\n        if changed:\n            connection.execute(\n",
    "            normalized_attempts.append(normalized)\n            changed = changed or attempt_changed\n\n        any_unknown_cost = any(\n            CostEvidenceKind(\n                str(attempt.get(\"cost_evidence\", CostEvidenceKind.UNKNOWN.value))\n            )\n            == CostEvidenceKind.UNKNOWN\n            for attempt in normalized_attempts\n        )\n        stale_complete_aggregate = any_unknown_cost and (\n            bool(row[\"cost_evidence_complete\"]) or row[\"estimated_cost_usd\"] is not None\n        )\n        if changed or stale_complete_aggregate:\n            connection.execute(\n",
)

importer_tests = "tests/unit/infrastructure/test_litellm_importer.py"
with Path(importer_tests).open("a", encoding="utf-8") as handle:
    handle.write(
        '''\n\ndef test_temporally_ambiguous_or_overlapping_trace_is_rejected() -> None:\n    with pytest.raises(LiteLLMImportError, match="ambiguous attempt ordering"):\n        import_litellm_standard_logging_chain(\n            [\n                _payload(\n                    record_id="failed",\n                    call_id="call-a",\n                    status="failure",\n                    start_time=100.0,\n                    end_time=100.1,\n                    response_time=0.1,\n                ),\n                _payload(\n                    record_id="success",\n                    call_id="call-b",\n                    start_time=100.0,\n                    end_time=100.2,\n                    response_time=0.2,\n                ),\n            ]\n        )\n\n    with pytest.raises(LiteLLMImportError, match="overlapping LLM records"):\n        import_litellm_standard_logging_chain(\n            [\n                _payload(\n                    record_id="failed",\n                    call_id="call-a",\n                    status="failure",\n                    start_time=100.0,\n                    end_time=100.3,\n                    response_time=0.3,\n                ),\n                _payload(\n                    record_id="success",\n                    call_id="call-b",\n                    start_time=100.2,\n                    end_time=100.4,\n                    response_time=0.2,\n                ),\n            ]\n        )\n'''
    )

persistence_tests = "tests/unit/test_litellm_external_persistence.py"
replace_once(
    persistence_tests,
    "from inference_engine.domain.models.execution import CostEvidenceKind, ProviderAttempt\n",
    "from inference_engine.domain.models.execution import (\n    AttemptOutcome,\n    CostEvidenceKind,\n    ProviderAttempt,\n)\n",
)
replace_once(
    persistence_tests,
    '            outcome="succeeded",  # type: ignore[arg-type]\n',
    "            outcome=AttemptOutcome.SUCCEEDED,\n",
)
with Path(persistence_tests).open("a", encoding="utf-8") as handle:
    handle.write(
        '''\n\ndef test_sqlite_unknown_attempt_suppresses_stale_complete_aggregate(tmp_path) -> None:\n    trace = import_litellm_standard_logging_chain([_payload()])\n    path = tmp_path / "ledger.sqlite3"\n    ledger = SQLiteBenchmarkLedger(path)\n    _record(ledger, tmp_path, trace)\n\n    with sqlite3.connect(path) as connection:\n        raw_json = connection.execute(\n            "SELECT provider_attempts_json FROM benchmark_traces WHERE run_id = 'run-1'"\n        ).fetchone()[0]\n        attempts = json.loads(raw_json)\n        attempts[0]["reported_cost_usd"] = None\n        attempts[0]["cost_evidence"] = "unknown"\n        attempts[0]["cost_source"] = None\n        attempts[0]["cost_source_record_id"] = None\n        unknown_json = json.dumps(attempts, sort_keys=True)\n        for table in ("benchmark_traces", "benchmark_provider_usage"):\n            connection.execute(\n                f"""\n                UPDATE {table}\n                SET provider_attempts_json = ?, estimated_cost_usd = 0.0012,\n                    cost_evidence_complete = 1\n                WHERE run_id = 'run-1'\n                """,\n                (unknown_json,),\n            )\n\n    report = ledger.get_report("run-1")\n    restored = ledger.get_traces("run-1")[0]\n    usage = ledger.get_provider_usage("run-1")[0]\n\n    assert report.cost_evidence_complete is False\n    assert report.estimated_cost_usd is None\n    assert restored.cost_evidence_complete is False\n    assert restored.estimated_cost_usd is None\n    assert restored.provider_attempts[0].cost_evidence == CostEvidenceKind.UNKNOWN\n    assert usage.cost_evidence_complete is False\n    assert usage.estimated_cost_usd is None\n'''
    )
