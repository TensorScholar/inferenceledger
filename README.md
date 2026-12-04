# InferenceLedger

**Deterministic receipts, contract gates, and billing reconciliation for every inference change — so "it got cheaper and stayed good" becomes a reconstruction, not a claim.**

[![PyPI version](https://img.shields.io/pypi/v/inferenceledger.svg)](https://pypi.org/project/inferenceledger/)
[![Python](https://img.shields.io/badge/python-3.11%20%E2%80%93%203.12-blue.svg)](https://pypi.org/project/inferenceledger/)
[![CI](https://github.com/TensorScholar/inferenceledger/actions/workflows/ci.yml/badge.svg)](https://github.com/TensorScholar/inferenceledger/actions/workflows/ci.yml)
[![License](https://img.shields.io/badge/license-MIT-green.svg)](./LICENSE)

---

## Why InferenceLedger?

Three failure modes dominate production LLM migrations. All three are deterministic failures, and all three are invisible in a dashboard that only reports means.

| Production pain point | What goes wrong today | What InferenceLedger does instead |
| --- | --- | --- |
| **Silent LLM contract drift** | A provider ships a new model revision, changes a tokenizer, or starts emitting a different response shape. Your eval suite still passes on the 20 prompts you remember, so the migration ships. | Every workload item is pinned by immutable `workload_item_id` and a SHA-256 workload hash. Baseline and candidate runs are paired by item identity — never by request UUID, list position, or wall-clock order. Identity mismatch is **fail-closed**: no paired claim is emitted at all. |
| **Unverified usage / billing discrepancies** | Your router estimates a cost from a rate card, the provider bills something else, and a retried or failed call is silently recorded as `$0.00`. The invoice arrives and nobody can reconstruct which request did what. | Cost is carried on the **provider attempt chain**, with explicit provenance (`calculated_from_usage` vs `reported_by_execution_stack`). `estimated_cost_usd` is `null` whenever the executed chain has unknown cost, so an unpriced failure can never masquerade as a free one. `reconcile_run_costs()` pairs route-side estimates against observed execution chains and reports coverage, deviation, and divergence. |
| **Non-deterministic audit trails** | Two engineers run the same migration twice and get different SHIP/NO-GO answers, because the gate inferred its own thresholds from the data it was asked to judge. | Margins are **predeclared**, required, and non-compensatory: a win on latency can never offset a loss on cost. Uncertainty is seeded, reproducible BCa bootstrap plus exact one-sided binomial bounds. Missing evidence yields `INCONCLUSIVE`, not a silent pass. |

The product boundary is *bounded inference-change assurance*: does a specific model, provider, or execution-policy change satisfy predeclared quality, reliability, latency, and economic requirements for a defined workload — and can the evidence and the remaining uncertainty be reconstructed?

---

## 60-Second Quickstart

Install from PyPI (Python 3.11–3.12):

```bash
pip install inferenceledger
```

Then run the offline, deterministic walkthrough in [`examples/quickstart.py`](./examples/quickstart.py) — no API key, no network:

```bash
python examples/quickstart.py
```

Actual captured output (verified against the published `0.1.0` wheel):

```text
$ python examples/quickstart.py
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

Read the result the way the gate reads it:

- **`mean_cost_delta` FAILS** — the candidate run costs 3× the predeclared margin, so the migration is rejected regardless of every other metric.
- **`mean_successful_latency_delta` is REVIEW** — the mean is *faster* (−1.2 ms), but the exact upper bound is +5.67 ms because 4 requests each paid a failed attempt first. Uncertainty crossing a predeclared margin is not a pass.
- **`decision=no_go`** — a single required check failed. Nothing compensates.

### A real receipt

The CLI smoke path writes one append-only JSON receipt per request. This is an actual captured receipt from a real 401 against the OpenAI-compatible transport — note `estimated_cost_usd: null` and `cost_evidence_complete: false`:

```json
{
  "cache_hit": false,
  "completion_tokens": 0,
  "cost_evidence_complete": false,
  "error_type": "authentication",
  "estimated_cost_usd": null,
  "latency_ms": 1537,
  "model": "gpt-4o-mini",
  "pricing_table_version": "unpriced",
  "prompt_tokens": 0,
  "provider": "openai",
  "provider_attempts": [
    {
      "attempt_index": 1,
      "calculated_cost_usd": null,
      "cost_evidence": "unknown",
      "error_type": "authentication",
      "latency_ms": 1537,
      "model": "gpt-4o-mini",
      "outcome": "failed",
      "provider": "openai",
      "status_code": 401
    }
  ],
  "provider_attempt_count": 1,
  "provider_retry_count": 0,
  "total_tokens": 0
}
```

An unpriced, failed attempt is never recorded as `$0.00`.

---

## Architecture

```
        ┌──────────────────────────────────────────────────────┐
        │                  WORKLOAD (frozen)                   │
        │    workload_item_id + SHA-256 hash + segment tags    │
        └──────────────────────────────────────────────────────┘
                                    │
                   └────────────────┬────────────────┘
                   │                                 │
    ┌────────────────────────────┐    ┌────────────────────────────┐
    │        BASELINE RUN        │    │       CANDIDATE RUN        │
    │ provider + model or policy │    │ provider + model or policy │
    └────────────────────────────┘    └────────────────────────────┘
                   └────────────────┬────────────────┘
                   │                │                │
        ┌───────────────────────────────────────────────────────┐
        │                     RECEIPT LEDGER                    │
        │ RequestTrace · provider attempt chain · cost evidence │
        │  RouteTrace    · PricingQuote provenance · divergence │
        │   SQLiteBenchmarkLedger (schema v7, WAL) + JSONL log  │
        └───────────────────────────────────────────────────────┘
                                    │
                ┌───────────────────┴───────────────────┐
                │                                       │
┌──────────────────────────────┐        ┌───────────────────────────────┐
│    BILLING RECONCILIATION    │        │         CONTRACT GATE         │
│  route estimate vs observed  │        │ predeclared, non-compensatory │
│  execution cost, coverage,   │        │  margins on cost · failure ·  │
│ deviation, divergence, retry │        │  latency · accepted outcome · │
│        amplification         │        │         quality floor         │
└──────────────────────────────┘        └───────────────────────────────┘
                └───────────────────┬───────────────────┘
                │                   │                   │
                ┌──────────────────────────────────────┐
                │          MIGRATION DECISION          │
                │ ship | review | no_go | inconclusive │
                └──────────────────────────────────────┘

  every branch fails closed: unpriced → null, unverified → INCONCLUSIVE

```

Every branch fails closed. If a metric cannot be computed — because coverage is short, because a required floor was never registered, or because the workload hashes differ — the decision degrades to `INCONCLUSIVE`. Silence is never interpreted as success.

---

## Core capabilities

| Capability | What it guarantees | Entry point |
| --- | --- | --- |
| Workload-paired comparison | Pairing by immutable `workload_item_id`; strict hash/item-set/tag identity checks before any claim | `compare_paired_runs()` |
| Seeded BCa bootstrap | Reproducible candidate-minus-baseline mean-difference intervals with explicit zero-variance suppression | `paired_mean_difference_bca()` |
| Exact binomial bounds | One-sided exact Clopper–Pearson style bounds for failure harm, accepted-outcome harm, and quality floors | `exact_binomial_lower_confidence_bound()`, `exact_binomial_upper_confidence_bound()` |
| Non-compensatory Change Gate | Every required metric independently SHIP/REVIEW/FAIL/INCONCLUSIVE; no cross-metric offset | `evaluate_change_gate()` |
| Attempt-chain cost evidence | Per-attempt cost origin; retries are new attempts; unknown cost is `null`, never zero | `ProviderAttempt`, `RequestTrace` |
| Billing reconciliation | Route estimate vs observed execution cost with coverage, deviation, divergence, and retry amplification | `reconcile_run_costs()` |
| SQLite receipt ledger | Append-only run, trace, route, and usage persistence with tamper-rejection tests | `SQLiteBenchmarkLedger` |
| Fail-closed decision bundle | Decision evidence completeness contract: explicit unavailability is never collapsed into "missing" | `audit_decision_completeness.py` |
| Reproducible CI | Pinned Python 3.12 / macOS ARM64 dependency lock verified in CI | `check_ci_dependency_lock.py` |

### CLI reference

```console
$ inferenceledger --help
usage: inferenceledger [-h] {smoke} ...

InferenceLedger command-line interface.

positional arguments:
  {smoke}
    smoke     Run the existing OpenAI-compatible smoke transport.

options:
  -h, --help  show this help message and exit
```

| Command | Purpose | Key flags |
| --- | --- | --- |
| `inferenceledger smoke --prompt "…"` | Execute one OpenAI-compatible request and append its receipt | `--provider` (openai), `--execution-provider`, `--pricing-provider`, `--model` (default `gpt-4o-mini`), `--prompt` (required), `--base-url`, `--timeout-seconds` (30.0), `--max-tokens` (128), `--temperature` (0.0), `--log-path` (`reports/request-ledger.jsonl`) |
| `inference-smoke --prompt "…"` | Compatibility alias of the same path, retained for the `0.1.x` line | identical |

Exit codes are explicit: `2` when `OPENAI_API_KEY` is absent, `1` on a provider error (with `provider_error=<taxonomy>` printed), `0` on success. The `openai` transport requires the provider extra: `pip install 'inferenceledger[providers]'`.

The deterministic workflow scripts (`compare_paired.py`, `decide_change.py`, `audit_evidence_manifest.py`, `audit_decision_completeness.py`) run from a checkout with `PYTHONPATH=src`; see [`docs/16_AUTHORITATIVE_PILOT_DECISION_PATH.md`](./docs/16_AUTHORITATIVE_PILOT_DECISION_PATH.md).

---

## The TensorScholar Deterministic Governance Stack

Six packages, one contract: an action, migration, or answer is only trustworthy if its evidence can be reconstructed.

| Package | One line | PyPI |
| --- | --- | --- |
| [`inferenceledger`](https://github.com/TensorScholar/inferenceledger) | Bounded inference-change assurance: receipts, contract gates, and billing reconciliation for model/provider/policy changes. | [0.1.0](https://pypi.org/project/inferenceledger/) |
| [`decisionlock`](https://github.com/TensorScholar/decisionlock) | Provider-neutral action integrity: decision-bound credential ceilings and verifiable execution evidence for MCP tool calls. | [0.2.0rc4](https://pypi.org/project/decisionlock/) |
| [`permitdiff`](https://github.com/TensorScholar/permitdiff) | CI gate that detects when an AI-agent permission change can grant more power. | [0.1.0rc3](https://pypi.org/project/permitdiff/) |
| [`proofdiff`](https://github.com/TensorScholar/proofdiff) | Evidence-first behavioural change analysis for evolving AI systems. | [0.1.1](https://pypi.org/project/proofdiff/) |
| [`claimseal`](https://github.com/TensorScholar/claimseal) | Evidence-governed RFP and security-questionnaire automation. | [0.1.0rc2](https://pypi.org/project/claimseal/) |
| [`casecommit`](https://github.com/TensorScholar/casecommit) | Approval-gated support resolution with grounded evidence and measurable outcomes. | [0.1.0rc2](https://pypi.org/project/casecommit/) |

```bash
pip install inferenceledger decisionlock permitdiff proofdiff claimseal casecommit
```

---

## Development

```bash
pip install -e '.[dev]'
make check          # ruff check src tests · mypy src · pytest
```

CI runs the same three gates on Python 3.12 / macOS ARM64 against a pinned, verified dependency lock (`requirements/ci-py312-macos-arm64.txt`).

### Evidence boundary

This repository makes no production-readiness claim. Verification levels are stated explicitly and are never collapsed into each other:

| Level | Meaning |
| --- | --- |
| `ENGINEERING_VERIFIED` | Code, contracts, and tests pass in the stated engineering environment. |
| `EXTERNALLY_EXECUTED` | A real external system or provider participated; the target claim may still be unsupported. |
| `EXTERNALLY_VALIDATED` | A predeclared external claim was tested and supported within scope. |
| `PILOT_VALIDATED` | A real external decision owner/workload plus preregistered comparative use produced decision evidence. |
| `COMMERCIALLY_VALIDATED` | Genuine buyer or commercial evidence. |
| `PRODUCTION_GUARANTEED` | Not claimed by this repository. |

Current status: engineering-verified on the selected pilot path (`Freeze → Capture → Ledger → Verify → Decide`). The first comparative external pilot is **not frozen**, not executed, and its owner, workload, and authorization are external facts this repository cannot supply. Prototype capability ≠ validated behaviour ≠ production guarantee.

Historical experiment outcomes are immutable: Mission 4 and Mission 5 remain `INCONCLUSIVE`, and Mission 6B-OR remains `EXTERNALLY_EXECUTED / VALIDATED_MISMATCH`. Mission 6B-OR reconciled request-level gateway billing within its own frozen experiment; that result is not direct provider billing-ledger or final-invoice validation.

### Repository map

| Path | Contents |
| --- | --- |
| `src/inference_engine/benchmarking/` | Change gate, paired comparison, statistics, reconciliation, ledger, pilot contracts |
| `src/inference_engine/infrastructure/` | OpenAI-compatible backend, retry policy, error taxonomy, JSONL request log |
| `src/inference_engine/domain/` | Cost pricing, execution attempts, routing, batch and streaming models |
| `tests/` | 370 passing tests (1 skipped), including tamper-rejection and fail-closed boundary tests |
| `docs/` | Protocol, strategy, pilot, and reproducibility documentation |
| `examples/quickstart.py` | The deterministic offline walkthrough shown above |

---

## License

MIT — see [LICENSE](./LICENSE).