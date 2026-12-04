<h1 align="center">inferenceledger</h1>

<p align="center">
  <strong>Paired evidence, attempt-level billing reconciliation, and predeclared release gates for LLM migrations.</strong>
</p>

<p align="center">
  <a href="https://pypi.org/project/inferenceledger/"><img alt="PyPI" src="https://img.shields.io/pypi/v/inferenceledger.svg"></a>
  <a href="https://github.com/TensorScholar/inferenceledger/actions/workflows/ci.yml"><img alt="CI" src="https://img.shields.io/github/actions/workflow/status/TensorScholar/inferenceledger/ci.yml.svg?branch=main&amp;label=CI"></a>
  <a href="LICENSE"><img alt="License: MIT" src="https://img.shields.io/badge/license-MIT-64748b"></a>
</p>

You swap a model revision or route traffic to a cheaper provider. Your eval looks green and average latency drops—then the bill triples because silent retries burned tokens and failed calls logged as `$0.00`.

### Why not dashboard averages or a pytest script?

Observability dashboards and ad-hoc eval scripts usually compare unpaired means and coerce missing pricing to `$0.00`. Two bugs slip straight through: a handful of 120 ms retries can hide behind a faster mean latency, and unpriced failures make a broken candidate look cheap.

**InferenceLedger** pairs baseline and candidate runs by immutable `workload_item_id`, records every provider retry as a billable attempt (keeping unknown cost `null`, never zero), and checks predeclared, non-compensatory bounds with seeded BCa bootstrap and exact binomial intervals.

## Quickstart

Install from PyPI (Python 3.11–3.12) and see how 4 retried requests push a faster mean past a `+5 ms` latency margin:

```bash
python -m pip install inferenceledger
python - <<'PY'
from inference_engine.benchmarking.statistics import paired_mean_difference_bca

baseline  = [700.0 + (i % 5) * 20 for i in range(100)]
candidate = [b - 10.0 + (i % 3) * 4 + (120.0 if i in {7, 13, 21, 34} else 0.0) for i, b in enumerate(baseline)]

est = paired_mean_difference_bca(baseline=baseline, candidate=candidate)
print(f"mean={est.observed_mean_difference:+.2f} ms  95% BCa=[{est.confidence_interval_low:+.2f}, {est.confidence_interval_high:+.2f}] ms")
PY
```

```text
mean=-1.24 ms  95% BCa=[-4.72, +5.32] ms
```

### Full ledger, reconciliation, and Change Gate walkthrough

The 100-item synthetic walkthrough lives in `examples/quickstart.py` (not packaged in the wheel) and runs offline with no API key:

```bash
git clone https://github.com/TensorScholar/inferenceledger.git
cd inferenceledger
python examples/quickstart.py
```

```text
=== InferenceLedger quickstart (offline, deterministic) ===
workload sha256: a28e2f7186ea4926...  items: 100

[1] receipts
  run-baseline  model=gpt-4o-mini requests=100 success=100 failure=0 tokens=25500 est_cost_usd=0.015000 cost_complete=True attempts=100 retries=0
  run-candidate  model=gpt-4o requests=100 success=100 failure=0 tokens=25756 est_cost_usd=0.045080 cost_complete=True attempts=104 retries=4

[2] billing reconciliation (route estimate vs observed execution chain)
  comparable=100/100 route_estimated_usd=0.015000 observed_usd=0.045080 delta_percent=+200.5
  mean_abs_deviation_usd=0.000301 underestimated_rate=1.00 cost_incomplete=0 non_final_attempt_usd=0.000080

[3] contract gate (predeclared margins are non-compensatory)
  fail          overall:mean_cost_delta                    observed=+0.000301 threshold=0.000000
  pass          overall:failure_harm                       observed=+0.000000 threshold=0.050000
  review        overall:mean_successful_latency_delta      observed=-1.200000 threshold=5.000000
  pass          overall:accepted_outcome_harm              observed=+0.000000 threshold=0.050000
  pass          overall:candidate_accepted_outcome_floor   observed=+1.000000 threshold=0.950000
  -> decision=no_go (pass=3 fail=1 review=1 inconclusive=0)
```

`mean_cost_delta` fails (~3× baseline cost), `mean_successful_latency_delta` triggers `review` (mean is faster, upper 95% BCa bound crosses `+5 ms`), and `decision=no_go` refuses to let passing checks offset a failed margin.

## How a migration gets judged

<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="https://raw.githubusercontent.com/TensorScholar/inferenceledger/main/docs/assets/architecture-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="https://raw.githubusercontent.com/TensorScholar/inferenceledger/main/docs/assets/architecture-light.svg">
    <img alt="InferenceLedger pilot path: freeze inputs, capture the ledger, pair and reconcile evidence, then record a decision" src="https://raw.githubusercontent.com/TensorScholar/inferenceledger/main/docs/assets/architecture-light.svg" width="820">
  </picture>
</p>

The workflow runs `Freeze → Capture → Ledger → Verify → Decide` and fails closed on missing evidence (`INCONCLUSIVE`, never a silent pass):

| Primitive | What it enforces | Entry point |
| --- | --- | --- |
| Workload-paired diff | Pairs by `workload_item_id` inside a SHA-256 workload hash; aborts on hash or tag drift | `compare_paired_runs()` |
| Uncertainty bounds | Seeded BCa bootstrap for mean deltas; exact Clopper–Pearson bounds for failure and quality floors | `paired_mean_difference_bca()`, `exact_binomial_*_confidence_bound()` |
| Non-compensatory gate | Evaluates every predeclared margin independently (`ship`, `review`, `no_go`, `inconclusive`) | `evaluate_change_gate()` |
| Attempt-chain cost | Records retries as separate attempts; unpriced calls persist `estimated_cost_usd: null` | `ProviderAttempt`, `reconcile_run_costs()` |
| SQLite receipt ledger | Schema-v7 persistence with tamper-rejection tests; JSONL smoke logs are append-only | `SQLiteBenchmarkLedger` |

### Why failed calls never look free

When an unpriced or failed request hits the OpenAI-compatible smoke path, the JSONL receipt records `null` rather than `$0.00` (author-captured 401):

```json
{
  "cost_evidence_complete": false,
  "error_type": "authentication",
  "estimated_cost_usd": null,
  "latency_ms": 1537,
  "model": "gpt-4o-mini",
  "pricing_table_version": "unpriced",
  "provider_attempts": [
    {
      "attempt_index": 1,
      "calculated_cost_usd": null,
      "cost_evidence": "unknown",
      "outcome": "failed",
      "status_code": 401
    }
  ]
}
```

## CLI & Development

Install the provider extra (`pip install 'inferenceledger[providers]'`) to run one-off smoke captures (`inferenceledger smoke --prompt "…"`, aliased as `inference-smoke`; exits `0` on success, `1` on provider error, `2` when `OPENAI_API_KEY` is unset). Deterministic workflow scripts (`compare_paired.py`, `decide_change.py`, `audit_evidence_manifest.py`, `audit_decision_completeness.py`) run from a checkout with `PYTHONPATH=src`; see [`docs/16_AUTHORITATIVE_PILOT_DECISION_PATH.md`](./docs/16_AUTHORITATIVE_PILOT_DECISION_PATH.md).

```bash
python3.12 -m venv .venv
.venv/bin/python -m pip install -e '.[dev]'
make check          # ruff check src tests · mypy src · pytest
```

## Current Scope

InferenceLedger's boundary is bounded inference-change assurance (`Freeze → Capture → Ledger → Verify → Decide`); remaining routing and execution code is reference infrastructure for collecting evidence, not a standalone gateway.

The package is engineering-verified (`make check` on Python 3.12 / macOS ARM64) and makes no production-readiness claim. No external pilot has executed yet (`0` external calls, `$0` authorized spend; external, customer, and commercial validation have not started). Pilot status and historical experiment records live in [`docs/README.md`](./docs/README.md).

Part of the [TensorScholar](https://github.com/TensorScholar) stack. Licensed under [MIT](./LICENSE).
