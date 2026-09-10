# InferenceLedger Progress Tracker

> Canonical project-management state. Repository code/history remains authoritative for code state. Percentages are planning estimates, not measurements. `Latest CI-verified main code SHA` refers to the latest code-bearing main commit whose CI actually executed and passed; the self-hosted CI evidence below is the current zero-cost execution proof.

## Current control state

- **Overall project status:** IN_PROGRESS
- **Current code-bearing main SHA:** `e7a6e0ef3e38a7d4cf19472927ef5fb484e36dd1`
- **Latest CI-verified main code SHA:** `e7a6e0ef3e38a7d4cf19472927ef5fb484e36dd1`
- **Current active branch:** `main`
- **Current PR:** `#19` — “Preserve real LiteLLM unknown cache state” (MERGED)
- **Current engineering phase:** Zero-cost self-hosted CI ENGINEERING_VERIFIED; local LiteLLM execution-stack pilot ENGINEERING_VERIFIED; provider/invoice validation remains separate
- **Latest material milestone:** **FACT:** merged main SHA `e7a6e0ef3e38a7d4cf19472927ef5fb484e36dd1` passed push-triggered self-hosted CI run #149/job `103083273954` on repository runner `inferenceledger-mac-m2` with labels `self-hosted`, `macOS`, and `ARM64`. Checkout, Python 3.12 setup, isolated environment creation, install, Ruff, mypy, pytest, and cleanup all executed successfully. Logs report Python 3.12.14, Ruff “All checks passed”, mypy no issues in 90 source files, and pytest `210 passed, 1 skipped`. **FACT:** PR #19 run #148 also passed at its exact head. The merged pilot captured one real LiteLLM `1.100.1` StandardLoggingPayload from local Ollama `gemma3:270m`, reconstructed it, and passed JSONL/SQLite round-trips. This establishes only the observed local execution-stack slice; retry/fallback, callback completeness, cloud billing, and provider invoice validation remain separate. Issue #16 is closed with the earlier zero-cost CI evidence.
- **Local/GitHub code divergence:** `NONE / VERIFIED`; local `main` matches `origin/main` after the final tracker-state synchronization
- **Hosted CI state:** `CONFIRMED QUOTA EXHAUSTION / SUPERSEDED` — the repository owner confirmed GitHub-hosted Actions quota exhaustion; hosted runs #132 and #133 failed before runner assignment. The repository-scoped self-hosted path is now verified end-to-end.
- **Next critical action:** preserve the local-pilot evidence boundary; obtain a genuine retry/fallback trace only if it arises at zero cost, then pursue separately scoped provider/billing evidence without promoting the local result to cloud or commercial validation

## Readiness dimensions

| Dimension | Status | Planning estimate | Evidence level | Remaining work |
| --- | --- | ---: | --- | --- |
| Engineering core | ENGINEERING_VERIFIED | ~86% | PR #14 CI-verified; PR #15 independently local-validated; PR #17 current-head and post-merge self-hosted gates passed | Later cleanup/release work; external validation remains separate |
| Evidence/economic correctness | ENGINEERING_VERIFIED | ~91% | Attempt provenance, canonical pricing, fail-closed persistence, reported-cost reconciliation | External provider/billing comparison |
| Statistics/change decision | ENGINEERING_VERIFIED | ~90% | Paired evidence + non-compensatory gate | Sparse-binary/non-inferiority/tail research where justified |
| External-stack validation | IN_PROGRESS | ~60% | One real local LiteLLM/Ollama StandardLoggingPayload captured, imported, and persisted; callback completeness and cloud behavior remain unvalidated | Retry/fallback evidence if freely available; provider/billing comparison |
| Product readiness / sellable MVP | IN_PROGRESS | ~66% | Product thesis + decision evidence components | Real migration artifact, completeness contract, reliable CI gate, docs |
| External validity | IN_PROGRESS | ~20% | One real local LiteLLM execution captured; no cloud execution or billing evidence | Provider/billing comparison + migration experiment |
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
| GitHub-hosted CI execution | BLOCKED / SUPERSEDED | 0% | **FACT:** repository owner confirmed Actions quota exhaustion; runs #132/#133 failed before steps executed | issue #16; runs #132/#133 | Hosted execution is unavailable under the exhausted quota | Preserve historical failure evidence; use repository self-hosted CI |
| Repository self-hosted CI execution | ENGINEERING_VERIFIED | 100% | **FACT:** PR #17 final-head run #142, merged-main run #143, and status-only main update run #144 passed on runner `inferenceledger-mac-m2` with matching labels; Checkout, Python 3.12 setup, isolated environment, install, Ruff, mypy, pytest, and cleanup executed | PR #17 / runs #142–#144; merged SHA `616d3c69...` | None for this infrastructure slice; keep the private repository-scoped runner boundary | Preserve the runner boundary and CI contract |
| Real LiteLLM telemetry pilot | ENGINEERING_VERIFIED (local slice) | 100% | **FACT:** one genuine non-streaming LiteLLM `StandardLoggingPayload` from local Ollama was captured before transformation, reconstructed, and round-tripped through JSONL and SQLite; raw SHA-256 and sanitized source are recorded in the pilot report | PR #19 / merged `e7a6e0e...`; PR CI #148; main CI #149 | No retry/fallback chain arose; callback completeness, streaming, cloud billing, provider invoice equivalence, and commercial validity remain **INSUFFICIENT EVIDENCE / INCONCLUSIVE** | Preserve the boundary; collect only additional real evidence |
| Provider / invoice cost validation | NOT_STARTED | 0% | **INSUFFICIENT EVIDENCE / INCONCLUSIVE** | — | Requires raw provider/billing evidence | Compare reported/reconstructed/billed amounts |
| Real migration experiment | NOT_STARTED | 0% | **INSUFFICIENT EVIDENCE / INCONCLUSIVE** | — | Requires versioned real workload | Produce first defensible change decision bundle |
| Commercial validation | NOT_STARTED | ~15% | **INSUFFICIENT EVIDENCE / INCONCLUSIVE** | — | No pilot customer/buyer evidence | Conduct buyer discovery after first real evidence artifact |

## Current blockers / uncertainty

1. **GitHub-hosted CI:** **FACT — resolved/superseded:** the repository owner confirmed Actions quota exhaustion. Runs #132 and #133 failed before any workflow step executed. The repository-scoped self-hosted runner passed both the PR and merged-main gates; issue #16 is closed.
2. **Real telemetry:** **FACT — local slice completed:** one actual LiteLLM `StandardLoggingPayload` was captured and audited. Synthetic fixtures remain insufficient for external claims; no genuine retry/fallback chain was observed.
3. **External validity:** the local pilot does not establish callback completeness, streaming behavior, cloud-provider reliability, or production behavior.
4. **Invoice validity:** execution-stack-reported local zero cost is not provider invoice evidence; provider/billing comparison remains **INSUFFICIENT EVIDENCE / INCONCLUSIVE**.
5. **Commercial validity:** no real buyer/pilot evidence; commercial readiness remains **INSUFFICIENT EVIDENCE / INCONCLUSIVE**.

## Product boundary guardrail

InferenceLedger remains an evidence system for deciding whether an inference change is financially, statistically, and operationally safe. The internal router/executor is reference substrate, not the commercial moat. Do not prioritize generic gateway/dashboard/platform feature creep before external evidence → real migration → trustworthy decision → buyer value is proven.
