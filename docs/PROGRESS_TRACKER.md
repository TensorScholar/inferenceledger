# InferenceLedger Progress Tracker

> Canonical project-management state. Repository code/history remains authoritative for code state. Percentages are planning estimates, not measurements. `Latest CI-verified main code SHA` refers to the latest code-bearing main commit whose CI actually executed and passed; the self-hosted CI evidence below is the current zero-cost execution proof.

## Current control state

- **Overall project status:** IN_PROGRESS
- **Current code-bearing main SHA:** `d61804140e269cc6a7825aec88cb7a4bff6c74c9`
- **Latest CI-verified main code SHA:** `d61804140e269cc6a7825aec88cb7a4bff6c74c9`
- **Current active branch:** `main`
- **Current PR:** `#22` — “Correct Mission 4 timeline provenance and require Git-locked specs” (MERGED)
- **Current engineering phase:** Zero-cost self-hosted CI ENGINEERING_VERIFIED; local LiteLLM execution-stack pilot ENGINEERING_VERIFIED; first local-synthetic migration Change Gate ENGINEERING_VERIFIED as `INCONCLUSIVE`; Mission 4 timeline/pre-registration repair ENGINEERING_VERIFIED; provider/invoice validation remains separate
- **Latest material milestone:** **FACT:** merge SHA `16d77c94ae7158f9ea820405d5b770ee7c3acfd3` (code-bearing `d61804140e269cc6a7825aec88cb7a4bff6c74c9`) passed push-triggered self-hosted CI run #156/job `103106913173` on repository runner `inferenceledger-mac-m2` with labels `self-hosted`, `macOS`, and `ARM64`. Checkout, Python 3.12 setup, isolated environment creation, install, Ruff, mypy, pytest, and cleanup all executed successfully. Logs report Python 3.12.14, Ruff “All checks passed”, mypy no issues in 92 source files, and pytest `231 passed, 1 skipped`. **FACT:** PR #22 run #155/job `103106392522` also passed at exact head `d618041`. The Mission 4 Change Gate decision remains `INCONCLUSIVE`. The impossible `captured_at_utc=2026-09-11T00:30:00Z` placeholder was withdrawn; execution interval is derived from LiteLLM `startTime`/`endTime`. **INSUFFICIENT EVIDENCE:** declared pre-registration is not independently Git-proven. Customer-workload validity, provider invoice validation, and commercial readiness remain separate.
- **Local/GitHub code divergence:** `NONE / VERIFIED`; local `main` matches `origin/main` after the final tracker-state synchronization
- **Hosted CI state:** `CONFIRMED QUOTA EXHAUSTION / SUPERSEDED` — the repository owner confirmed GitHub-hosted Actions quota exhaustion; hosted runs #132 and #133 failed before runner assignment. The repository-scoped self-hosted path is now verified end-to-end.
- **Next critical action:** preserve the `INCONCLUSIVE` local-synthetic decision boundary; commit experiment specifications before future executions; do not promote this result to SHIP, invoice validation, or commercial readiness.

## Readiness dimensions

| Dimension | Status | Planning estimate | Evidence level | Remaining work |
| --- | --- | ---: | --- | --- |
| Engineering core | ENGINEERING_VERIFIED | ~86% | PR #14 CI-verified; PR #15 independently local-validated; PR #17 current-head and post-merge self-hosted gates passed | Later cleanup/release work; external validation remains separate |
| Evidence/economic correctness | ENGINEERING_VERIFIED | ~91% | Attempt provenance, canonical pricing, fail-closed persistence, reported-cost reconciliation | External provider/billing comparison |
| Statistics/change decision | ENGINEERING_VERIFIED | ~92% | Paired evidence + non-compensatory gate ran on 32 real local pairs; decision `INCONCLUSIVE` | Sparse-binary/zero-variance cost and attempt CIs; tail research only if justified |
| External-stack validation | IN_PROGRESS | ~62% | Local LiteLLM/Ollama StandardLoggingPayload traces now include the original single-payload pilot plus 64 JSON-mode experiment completions; callback completeness and cloud behavior remain unvalidated | Retry/fallback evidence if freely available; provider/billing comparison |
| Product readiness / sellable MVP | IN_PROGRESS | ~68% | Product thesis + first replayable decision artifact (`INCONCLUSIVE`, synthetic) | Customer/reference workload; completeness contract; docs |
| External validity | IN_PROGRESS | ~20% | Local synthetic JSON-mode experiment only; no cloud execution or billing evidence | Provider/billing comparison + non-synthetic workload |
| Commercial validation | NOT_STARTED | ~15% | No buyer/pilot evidence | Problem interviews and real pilot customer |
| Overall validated-product path | IN_PROGRESS | ~72% | Planning estimate only | External + commercial evidence dominate remaining uncertainty |

## Milestones

| Phase / milestone | Status | Progress | Evidence level | Relevant PR / commit | Remaining work / blockers | Next critical action |
| --- | --- | ---: | --- | --- | --- | --- |
| Provider-attempt evidence | ENGINEERING_VERIFIED | 100% | Internal engineering | merged before PR #8 | External billing validity not implied | Preserve invariant |
| Provider-aware pricing provenance / single authority | ENGINEERING_VERIFIED | 100% | Internal engineering | merged before PR #8 | Invoice accuracy unvalidated | Provider-cost validation pilot |
| Route cost provenance | ENGINEERING_VERIFIED | 100% | Internal engineering | PR #8 | None in current slice | Preserve provenance |
| Estimate vs observed reconciliation | ENGINEERING_VERIFIED | 100% | Internal engineering | PR #9 + PR #14 | Real external-cost validation remains | Validate against real telemetry |
| Segment-aware evidence | ENGINEERING_VERIFIED | 100% | Internal engineering | PR #10 | Customer/reference workload validation | Preserve segment fail-closed behavior |
| Workload-paired statistics | ENGINEERING_VERIFIED | 100% | Internal engineering | PR #11 | Tail/non-inferiority extensions | Research only when needed |
| Non-compensatory change gate | ENGINEERING_VERIFIED | 100% | Internal engineering | PR #12 | Larger-sample / non-synthetic validation | Preserve non-compensatory INCONCLUSIVE fail-closed |
| Generic external-reported cost contract | ENGINEERING_VERIFIED | 100% | Internal engineering | PR #13 / `e36b86a4...` | External source validation | Real telemetry pilot |
| LiteLLM StandardLoggingPayload ingestion | ENGINEERING_VERIFIED | 100% | Internal engineering only | PR #14 / `9336c827...` | No real telemetry/invoice evidence yet | Preserve adapter semantics during pilot |
| Dev-toolchain Ruff reproducibility | ENGINEERING_VERIFIED | 100% | Independent macOS local validation; hosted CI unavailable before runner execution | PR #15 / `1803e61c...` | GitHub-hosted CI outage/entitlement issue is tracked separately | Preserve `ruff>=0.16.6,<1` floor |
| GitHub-hosted CI execution | BLOCKED / SUPERSEDED | 0% | **FACT:** repository owner confirmed Actions quota exhaustion; runs #132/#133 failed before steps executed | issue #16; runs #132/#133 | Hosted execution is unavailable under the exhausted quota | Preserve historical failure evidence; use repository self-hosted CI |
| Repository self-hosted CI execution | ENGINEERING_VERIFIED | 100% | **FACT:** PR #17 final-head run #142, merged-main run #143, and status-only main update run #144 passed on runner `inferenceledger-mac-m2` with matching labels; Checkout, Python 3.12 setup, isolated environment, install, Ruff, mypy, pytest, and cleanup executed | PR #17 / runs #142–#144; merged SHA `616d3c69...` | None for this infrastructure slice; keep the private repository-scoped runner boundary | Preserve the runner boundary and CI contract |
| Real LiteLLM telemetry pilot | ENGINEERING_VERIFIED (local slice) | 100% | **FACT:** one genuine non-streaming LiteLLM `StandardLoggingPayload` from local Ollama was captured before transformation, reconstructed, and round-tripped through JSONL and SQLite; raw SHA-256 and sanitized source are recorded in the pilot report | PR #19 / merged `e7a6e0e...`; PR CI #148; main CI #149 | No retry/fallback chain arose; callback completeness, streaming, cloud billing, provider invoice equivalence, and commercial validity remain **INSUFFICIENT EVIDENCE / INCONCLUSIVE** | Preserve the boundary; collect only additional real evidence |
| Provider / invoice cost validation | NOT_STARTED | 0% | **INSUFFICIENT EVIDENCE / INCONCLUSIVE** | — | Requires raw provider/billing evidence | Compare reported/reconstructed/billed amounts |
| Real migration experiment | ENGINEERING_VERIFIED (local synthetic slice) | 100% | **FACT:** JSON-mode baseline vs candidate on `json-contract-synthetic-v1` (SHA-256 `04157fc5e5c084c25c7705c6f729b5697f3667ed2086d2291fdcb3762a039933`); 32/32 `workload_item_id` pairs; Change Gate `INCONCLUSIVE` (2 pass / 0 fail / 4 review / 6 inconclusive). Canonical report: `benchmarks/reports/local-json-mode-20260911/decision.md`. **INSUFFICIENT EVIDENCE:** declared `PRE_REGISTERED_BEFORE_EXECUTION` is self-declared; spec and results first entered Git together in `67825bb` after execution. Timeline placeholder `captured_at_utc=00:30Z` withdrawn in PR #22 | PR #21 / code `67825bb`; merge `dcb493f`; PR CI #152; main CI #153; provenance repair PR #22 / `d618041`; PR CI #155; main CI #156 | Not a customer or published-reference workload; local reported $0 is not invoice evidence; n=32 cannot SHIP 5% binary-harm bounds; historical pre-registration is not independently Git-proven | Preserve `INCONCLUSIVE`; do not start invoice validation from this result |
| Commercial validation | NOT_STARTED | ~15% | **INSUFFICIENT EVIDENCE / INCONCLUSIVE** | — | No pilot customer/buyer evidence | Conduct buyer discovery after first real evidence artifact |

## Current blockers / uncertainty

1. **GitHub-hosted CI:** **FACT — resolved/superseded:** the repository owner confirmed Actions quota exhaustion. Runs #132 and #133 failed before any workflow step executed. The repository-scoped self-hosted runner passed both the PR and merged-main gates; issue #16 is closed.
2. **Real telemetry:** **FACT — local slice completed:** one audited LiteLLM payload plus 64 local JSON-mode experiment completions were captured and imported. Synthetic fixtures remain insufficient for external claims; no genuine retry/fallback chain was observed.
3. **External validity:** the local synthetic JSON-mode experiment does not establish callback completeness, streaming behavior, cloud-provider reliability, customer-workload validity, or production behavior.
4. **Invoice validity:** execution-stack-reported local zero cost is not provider invoice evidence; provider/billing comparison remains **INSUFFICIENT EVIDENCE / INCONCLUSIVE**.
5. **Commercial validity:** no real buyer/pilot evidence; commercial readiness remains **INSUFFICIENT EVIDENCE / INCONCLUSIVE**.
6. **Decision sufficiency:** **FACT:** the first Change Gate run is `INCONCLUSIVE`. Zero-variance cost/attempt/retry deltas suppress CIs; 0/32 binary-harm events have an exact 95% upper bound ≈ 0.089, which crosses the 5% policy. This is fail-closed behavior, not a SHIP.
7. **Historical pre-registration:** **INSUFFICIENT EVIDENCE:** Mission 4 declared `PRE_REGISTERED_BEFORE_EXECUTION`, but Git cannot independently prove the spec was immutable before execution. Future experiments must commit a clean specification before running.

## Product boundary guardrail

InferenceLedger remains an evidence system for deciding whether an inference change is financially, statistically, and operationally safe. The internal router/executor is reference substrate, not the commercial moat. Do not prioritize generic gateway/dashboard/platform feature creep before external evidence → real migration → trustworthy decision → buyer value is proven.
