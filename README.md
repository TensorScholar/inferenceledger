# inferenceledger

`inferenceledger` compares baseline and candidate LLM runs on the same SHA-256-pinned workload and blocks rollouts if any required floor regresses, using seeded BCa bootstrap and exact Clopper-Pearson bounds. Every provider retry attempt is logged to SQLite (schema v7), unpriced or failed calls stay SQL `null` instead of `$0.00`, and gateway billing reconciles with exact `Decimal` arithmetic.

Case study: https://muhammad-atashi.pages.dev/work/inferenceledger | Release: `v0.1.0` (MIT, Python 3.11–3.12, PyPI `inferenceledger`)

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/pipeline-dark.svg">
  <source media="(prefers-color-scheme: light)" srcset="assets/pipeline-light.svg">
  <img alt="InferenceLedger pipeline: Freeze, Capture, Ledger, Verify, and Decide with SQLite retry chains, Decimal billing, and BCa/Clopper-Pearson gates" src="assets/pipeline-light.svg" width="880">
</picture>

## Verify

```bash
python3.12 -m venv .venv && .venv/bin/python -m pip install -e '.[dev]'
make check
# Offline 100-item synthetic walkthrough: .venv/bin/python examples/quickstart.py
```

## What Is Verified

- **Local check gate (`make check`):** `ruff check src tests` passes, `mypy src` reports `0` issues across 110 source files, and `pytest` runs `370 passed, 1 skipped` (live provider smoke test skipped offline).
- **Retained decision ledger:** Records `2 INCONCLUSIVE`, `1 VALIDATED_MISMATCH`, and `0 APPROVE` (`p50` latency delta `14,226 ms → 9,912 ms`; mean delta `+137.40625 ms`). Public verdicts are `APPROVE`, `REJECT`, and `ABSTAIN`.
- **Fail-closed accounting:** Missing monetary evidence stays `null` (`cost_evidence_complete: false`) and resolves to `INCONCLUSIVE`; gains on one metric cannot offset a failed floor on another.

## Scope

The Task 5 external pilot has not started (`0` provider calls, `0` customer calls, `$0` authorized spend), so external validation, customer validation, and production readiness are not claimed. The tool only covers the `Freeze → Capture → Ledger → Verify → Decide` comparison loop; it is not an API gateway, general eval platform, RAG framework, agent orchestrator, or GPU/Kubernetes scheduler.

## Layout

```text
src/inference_engine/benchmarking/  # Paired diffs, BCa bootstrap, Clopper-Pearson bounds, SQLite v7 ledger
src/inference_engine/domain/        # Exact Decimal cost accounting, routing constraints, batching, caching
src/inference_engine/adapters/      # Provider adapters, execution accounting, CLI (cli.py)
scripts/ · examples/                # Deterministic pilot/audit scripts and offline quickstart.py
tests/                              # Unit and integration test suites (370 passed, 1 skipped)
```

License: [MIT](LICENSE) | Authoritative path: [docs/16_AUTHORITATIVE_PILOT_DECISION_PATH.md](docs/16_AUTHORITATIVE_PILOT_DECISION_PATH.md)
