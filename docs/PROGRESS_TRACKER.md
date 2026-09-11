# InferenceLedger Progress Tracker

> Canonical project-management state. Repository code/history remains authoritative for code state. Percentages are planning estimates, not measurements. `Latest CI-verified main code SHA` refers to the latest code-bearing main commit whose CI actually executed and passed; the self-hosted CI evidence below is the current zero-cost execution proof.

## Current control state

- **Overall project status:** IN_PROGRESS
- **Current code-bearing main SHA:** `de14046fc9f1d3b7b04296dcf9b396b9ba986a1c`
- **Latest CI-verified main code SHA:** `de14046fc9f1d3b7b04296dcf9b396b9ba986a1c`
- **Current active branch:** `main`
- **Current PR:** `#23` — “Run IFStruct v1.0 published-reference JSON-mode Change Gate” (MERGED)
- **Current engineering phase:** Zero-cost self-hosted CI ENGINEERING_VERIFIED; local LiteLLM execution-stack pilot ENGINEERING_VERIFIED; local-synthetic Change Gate ENGINEERING_VERIFIED as `INCONCLUSIVE`; Mission 4.1 Git-locked spec contract ENGINEERING_VERIFIED; first published-reference Change Gate ENGINEERING_VERIFIED as `INCONCLUSIVE` with `GIT_PROVEN` pre-registration; provider/invoice validation remains separate
- **Latest material milestone:** **FACT:** merge SHA `faa981bb7e4bc1677e2cd770cfb5acddfa103b43` (code-bearing `de14046fc9f1d3b7b04296dcf9b396b9ba986a1c`) passed push-triggered self-hosted CI run #159/job `103121754294` on repository runner `inferenceledger-mac-m2`. Logs report Python 3.12.14, Ruff “All checks passed”, mypy no issues in 94 source files, and pytest `257 passed, 1 skipped`. **FACT:** PR #23 run #158/job `103121420529` also passed at exact head `de14046`. **FACT:** IFStruct v1.0 JSON-wrapper experiment `ifstruct-json-mode-20260911` used 100/100 paired real local LiteLLM/Ollama executions; Change Gate `INCONCLUSIVE` (6 pass / 0 fail / 0 review / 2 inconclusive). Spec commit `d14a2e19443c72f58f9d21dcbf7e2694d85f12dd` at `2026-09-11T01:21:41Z` precedes telemetry earliest `startTime` `2026-09-11T01:22:32.043512Z`; pre-registration is `GIT_PROVEN`. Structure pass rate was 0/100 on both arms. Local reported $0 remains not invoice evidence. Customer-workload validity, provider invoice validation, and commercial readiness remain separate.
- **Local/GitHub code divergence:** `NONE / VERIFIED`; local `main` matches `origin/main` after the final tracker-state synchronization
- **Hosted CI state:** `CONFIRMED QUOTA EXHAUSTION / SUPERSEDED` — the repository owner confirmed GitHub-hosted Actions quota exhaustion; hosted runs #132 and #133 failed before runner assignment. The repository-scoped self-hosted path is now verified end-to-end.
- **Next critical action:** preserve both `INCONCLUSIVE` local decisions; do not promote the published-reference result to SHIP, invoice validation, customer validation, or commercial readiness.

## Readiness dimensions

| Dimension | Status | Planning estimate | Evidence level | Remaining work |
| --- | --- | ---: | --- | --- |
| Engineering core | ENGINEERING_VERIFIED | ~86% | PR #14 CI-verified; PR #15 independently local-validated; PR #17 current-head and post-merge self-hosted gates passed | Later cleanup/release work; external validation remains separate |
| Evidence/economic correctness | ENGINEERING_VERIFIED | ~91% | Attempt provenance, canonical pricing, fail-closed persistence, reported-cost reconciliation | External provider/billing comparison |
| Statistics/change decision | ENGINEERING_VERIFIED | ~92% | Paired evidence + non-compensatory gate ran on 32 synthetic and 100 published-reference local pairs; both decisions `INCONCLUSIVE` | Sparse-binary/zero-variance cost CIs; tail research only if justified |
| External-stack validation | IN_PROGRESS | ~64% | Local LiteLLM/Ollama traces now include the single-payload pilot, 64 synthetic JSON-mode completions, and 200 IFStruct completions; callback completeness and cloud behavior remain unvalidated | Retry/fallback evidence if freely available; provider/billing comparison |
| Product readiness / sellable MVP | IN_PROGRESS | ~70% | Product thesis + two replayable decision artifacts (both `INCONCLUSIVE`; synthetic then published-reference) | Customer workload; completeness contract; docs |
| External validity | IN_PROGRESS | ~28% | First published-reference subset executed locally; 0/100 IFStruct structure passes; no cloud execution or billing evidence | Provider/billing comparison + customer workload |
| Commercial validation | NOT_STARTED | ~15% | No buyer/pilot evidence | Problem interviews and real pilot customer |
| Overall validated-product path | IN_PROGRESS | ~72% | Planning estimate only; a second `INCONCLUSIVE` local experiment does not unlock economic or customer proof | External + commercial evidence dominate remaining uncertainty |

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
| Published-reference experiment | ENGINEERING_VERIFIED (local IFStruct slice) | 100% | **FACT:** IFStruct v1.0 JSON-wrapper subset `ifstruct-v1.0-json-wrapper-n100` (SHA-256 `35648eb88ea2b07008113e913b406186f5c9399cff3cf88bf853600fed2f7192`); 100/100 pairs; Change Gate `INCONCLUSIVE` (6 pass / 0 fail / 0 review / 2 inconclusive). Spec commit `d14a2e1` at `2026-09-11T01:21:41Z` precedes earliest `startTime` `2026-09-11T01:22:32.043512Z`; pre-registration `GIT_PROVEN`. Structure pass 0/100 both arms. Canonical report: `benchmarks/reports/ifstruct-json-mode-20260911/decision.md` | PR #23 / protocol `d14a2e1`; results `de14046`; merge `faa981b`; PR CI #158; main CI #159 | Not a customer or production workload; not official IFStruct leaderboard protocol; local $0 is not invoice evidence; 0/100 structure pass is a quality floor, not a SHIP | Preserve `INCONCLUSIVE`; do not start invoice, customer, or commercial validation from this result |
| Commercial validation | NOT_STARTED | ~15% | **INSUFFICIENT EVIDENCE / INCONCLUSIVE** | — | No pilot customer/buyer evidence | Conduct buyer discovery after first real evidence artifact |

## Current blockers / uncertainty

1. **GitHub-hosted CI:** **FACT — resolved/superseded:** the repository owner confirmed Actions quota exhaustion. Runs #132 and #133 failed before any workflow step executed. The repository-scoped self-hosted runner passed both the PR and merged-main gates; issue #16 is closed.
2. **Real telemetry:** **FACT — local slice completed:** one audited LiteLLM payload, 64 synthetic JSON-mode completions, and 200 IFStruct published-reference completions were captured and imported. No genuine retry/fallback chain was observed.
3. **External validity:** the local IFStruct JSON-wrapper experiment is published-reference, not customer or production traffic. It does not establish callback completeness, streaming behavior, cloud-provider reliability, or official IFStruct leaderboard comparability. Structure pass was 0/100 on `gemma3:270m`.
4. **Invoice validity:** execution-stack-reported local zero cost is not provider invoice evidence; provider/billing comparison remains **INSUFFICIENT EVIDENCE / INCONCLUSIVE**.
5. **Commercial validity:** no real buyer/pilot evidence; commercial readiness remains **INSUFFICIENT EVIDENCE / INCONCLUSIVE**.
6. **Decision sufficiency:** **FACT:** both Change Gate runs are `INCONCLUSIVE`. Local reported-cost zero-variance suppresses cost CIs. Mission 5 binary-harm 0/100 exact 95% upper bound ≈ 0.0295 is within 5%, but accepted-outcome pass is a floor effect (both arms failed every IFStruct check) and is not a quality success.
7. **Historical pre-registration:** **INSUFFICIENT EVIDENCE** for Mission 4. **FACT:** Mission 5 pre-registration is `GIT_PROVEN`.

## Product boundary guardrail

InferenceLedger remains an evidence system for deciding whether an inference change is financially, statistically, and operationally safe. The internal router/executor is reference substrate, not the commercial moat. Do not prioritize generic gateway/dashboard/platform feature creep before external evidence → real migration → trustworthy decision → buyer value is proven.
