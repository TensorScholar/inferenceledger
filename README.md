# inferenceledger

Paired LLM evaluation and attempt-level billing ledger that binds baseline and candidate runs via
immutable SHA-256 workload IDs and enforces non-compensatory release gates with seeded BCa bootstrap
and exact Clopper-Pearson bounds. Logs every provider retry attempt in SQLite (schema v7), storing
unpriced or failed calls as SQL `null` (never `$0.00`) and reconciling billing with exact `Decimal`.

Case study: https://muhammad-atashi.pages.dev/work/inferenceledger · Release: `v0.1.0` (MIT · Python 3.11–3.12 · PyPI `inferenceledger`)

## Verify

```bash
python3.12 -m venv .venv && .venv/bin/python -m pip install -e '.[dev]'
make check
# Offline 100-item synthetic walkthrough: .venv/bin/python examples/quickstart.py
```

## Measured & Boundaries

- **Engineering validation (`make check`):** `ruff check src tests` passes, `mypy src` passes with
  `0` issues across 110 source files, and `pytest` passes `370 passed, 1 skipped` (live provider
  smoke test skipped offline).
- **Retained snapshot outcomes:** Retained decision ledger records `2 INCONCLUSIVE`,
  `1 VALIDATED_MISMATCH`, and `0 APPROVE` (`p50` latency delta `14,226 ms → 9,912 ms`; mean delta
  `+137.40625 ms`); public verdicts are `APPROVE`, `REJECT`, and `ABSTAIN`.
- **Accounting invariants:** Missing monetary evidence stays `null` (`cost_evidence_complete: false`)
  and fails closed (`INCONCLUSIVE`); passing metrics cannot offset a failed predeclared floor.
- **Not claimed:** Task 5 external pilot has not started (`0` provider calls, `0` customer calls,
  `$0` authorized spend); external validation, customer validation, and production readiness are not
  claimed.
- **Scope limit:** Bounded to `Freeze → Capture → Ledger → Verify → Decide` inference-change
  assurance; not a generic API gateway, general eval platform, RAG framework, agent orchestrator, or
  GPU/Kubernetes scheduler.

## Layout

```text
src/inference_engine/benchmarking/  # Paired diffs, BCa bootstrap, Clopper-Pearson bounds, SQLite v7 ledger
src/inference_engine/domain/        # Exact Decimal cost accounting, routing constraints, batching, caching
src/inference_engine/adapters/      # Provider adapters, execution accounting, CLI (cli.py)
scripts/ · examples/                # Deterministic pilot/audit scripts and offline quickstart.py
tests/                              # Unit and integration test suites (370 passed, 1 skipped)
```

License: [MIT](LICENSE) · Authoritative path: [docs/16_AUTHORITATIVE_PILOT_DECISION_PATH.md](docs/16_AUTHORITATIVE_PILOT_DECISION_PATH.md)
