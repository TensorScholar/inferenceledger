# InferenceLedger Progress Tracker

> Canonical project-management state. Repository code/history remains authoritative for code state. Percentages are planning estimates, not measurements. `Latest CI-verified main code SHA` refers to the latest code-bearing main commit whose GitHub-hosted CI actually executed and passed; newer code-bearing commits may be independently validated while hosted CI is externally unavailable.

## Current control state

- **Overall project status:** IN_PROGRESS
- **Current code-bearing main SHA:** `1803e61caf545b9b1b64ee5426191669d9f72848`
- **Latest CI-verified main code SHA:** `9336c827c03c37a1a66107fd0d95d794153da2d8`
- **Current active branch:** `main`
- **Current PR:** `NONE` — PR #15 merged
- **Current engineering phase:** Restore GitHub-hosted CI execution, then resume real external evidence pilot
- **Latest material milestone:** PR #15 merged as `1803e61caf545b9b1b64ee5426191669d9f72848`; its one-line Ruff dependency-floor change was independently validated on macOS/Python 3.12.3 in an isolated `.venv` with Ruff PASS, mypy PASS, and pytest `208 passed, 1 skipped`
- **Local/GitHub code divergence:** `NONE / VERIFIED` for code-bearing main `1803e61caf545b9b1b64ee5426191669d9f72848`; local `main` was clean and matched `origin/main` after fast-forward
- **Hosted CI state:** `BLOCKED` — PR run #132 (initial + two retries) and main run #133 failed before runner assignment with no executed steps; tracked in issue #16
- **Next critical action:** verify the `TensorScholar` account/repository GitHub Actions usage, payment method, budget/spending-limit, and failed-run annotation; restore an actually executing hosted CI run; then acquire an unmodified real LiteLLM `StandardLoggingPayload` export and run the first source-to-ledger evidence audit

## Readiness dimensions

| Dimension | Status | Planning estimate | Evidence level | Remaining work |
| --- | --- | ---: | --- | --- |
| Engineering core | ENGINEERING_VERIFIED | ~86% | PR #14 CI-verified; PR #15 independently local-validated; hosted CI currently externally blocked | Restore hosted CI; later cleanup/release work |
| Evidence/economic correctness | ENGINEERING_VERIFIED | ~91% | Attempt provenance, canonical pricing, fail-closed persistence, reported-cost reconciliation | External provider/billing comparison |
| Statistics/change decision | ENGINEERING_VERIFIED | ~90% | Paired evidence + non-compensatory gate | Sparse-binary/non-inferiority/tail research where justified |
| External-stack validation | IN_PROGRESS | ~60% | LiteLLM ingestion semantics engineering-verified; no real telemetry yet | Real LiteLLM telemetry pilot |
| Product readiness / sellable MVP | IN_PROGRESS | ~66% | Product thesis + decision evidence components | Real migration artifact, completeness contract, reliable CI gate, docs |
| External validity | IN_PROGRESS | ~20% | Upstream LiteLLM semantics inspected; no real execution/billing evidence yet | Real telemetry + provider/billing comparison + migration experiment |
| Commercial validation | NOT_STARTED | ~15% | No buyer/pilot evidence | Problem interviews and real pilot customer |
| Overall validated-product path | IN_PROGRESS | ~71% | Planning estimate only | External + commercial evidence dominate remaining uncertainty |

## Milestones

| Phase / milestone | Status | Progress | Evidence level | Relevant PR / commit | Remaining work / blockers | Next critical action |
| --- | --- | ---: | --- | --- | --- | --- |
| Provider-attempt evidence | ENGINEERING_VERIFIED | 100% | Internal engineering | merged before PR #8 | External billing validity not implied | Preserve invariant |
| Provider-aware pricing provenance / single authority | ENGINEERING_VERIFIED | 100% | Internal engineering | merged before PR #8 | Invoice accuracy unvalidated | Provider-cost validation pilot |
| Route cost provenance | ENGINEERING_VERIFIED | 100% | Internal engineering | PR #8 | None in current slice | Preserve provenance |
| Estimate vs observed reconciliation | ENGINEERING_VERIFIED | 100% | Internal engineering | PR #9 + PR #14 | Real external-cost validation remains | Validate against real telemetry |
| Segment-aware evidence | ENGINEERING_VERIFIED | 100% | Internal engineering | PR #10 | Real workload validation | Real migration experiment |
| Workload-paired statistics | ENGINEERING_VERIFIED | 100% | Internal engineering | PR #11 | Tail/non-inferiority extensions | Research only when needed |
| Non-compensatory change gate | ENGINEERING_VERIFIED | 100% | Internal engineering | PR #12 | Real migration validation | Real migration experiment |
| Generic external-reported cost contract | ENGINEERING_VERIFIED | 100% | Internal engineering | PR #13 / `e36b86a4...` | External source validation | Real telemetry pilot |
| LiteLLM StandardLoggingPayload ingestion | ENGINEERING_VERIFIED | 100% | Internal engineering only | PR #14 / `9336c827...` | No real telemetry/invoice evidence yet | Preserve adapter semantics during pilot |
| Dev-toolchain Ruff reproducibility | ENGINEERING_VERIFIED | 100% | Independent macOS local validation; hosted CI unavailable before runner execution | PR #15 / `1803e61c...` | GitHub-hosted CI outage/entitlement issue is tracked separately | Preserve `ruff>=0.16.6,<1` floor |
| GitHub-hosted CI execution | BLOCKED | 0% | Pre-run failure evidence only; exact account-side root cause unverified | issue #16; runs #132/#133 | Hosted runner never assigned; account/repo Actions entitlement/billing/quota/spending state requires verification | Verify Actions billing/usage controls and failed-run annotation; rerun until steps actually execute |
| Real LiteLLM telemetry pilot | BLOCKED | 0% | **INSUFFICIENT EVIDENCE / INCONCLUSIVE** | — | No real LiteLLM telemetry source or suitable connected LiteLLM telemetry integration is available in this chat | Acquire an unmodified/sanitized real payload export and run source-to-ledger audit |
| Provider / invoice cost validation | NOT_STARTED | 0% | **INSUFFICIENT EVIDENCE / INCONCLUSIVE** | — | Requires raw provider/billing evidence | Compare reported/reconstructed/billed amounts |
| Real migration experiment | NOT_STARTED | 0% | **INSUFFICIENT EVIDENCE / INCONCLUSIVE** | — | Requires versioned real workload | Produce first defensible change decision bundle |
| Commercial validation | NOT_STARTED | ~15% | **INSUFFICIENT EVIDENCE / INCONCLUSIVE** | — | No pilot customer/buyer evidence | Conduct buyer discovery after first real evidence artifact |

## Current blockers / uncertainty

1. **GitHub-hosted CI:** runs #132 and #133 failed before any workflow step executed. GitHub Status showed Actions operational on 2026-09-08, so a repository/account-side entitlement, billing, quota, or spending-limit cause is plausible but remains **INFERENCE** until the account UI / run annotation is inspected. Tracked in issue #16.
2. **Real telemetry:** the next external-validation milestone cannot proceed without actual LiteLLM `StandardLoggingPayload` evidence. Synthetic fixtures are not a substitute.
3. **External validity:** engineering validation does not establish callback completeness or production behavior.
4. **Invoice validity:** execution-stack-reported cost is not provider invoice evidence.
5. **Commercial validity:** no real buyer/pilot evidence; commercial readiness remains **INSUFFICIENT EVIDENCE / INCONCLUSIVE**.

## Product boundary guardrail

InferenceLedger remains an evidence system for deciding whether an inference change is financially, statistically, and operationally safe. The internal router/executor is reference substrate, not the commercial moat. Do not prioritize generic gateway/dashboard/platform feature creep before external evidence → real migration → trustworthy decision → buyer value is proven.
