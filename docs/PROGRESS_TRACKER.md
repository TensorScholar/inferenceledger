# InferenceLedger Progress Tracker

> Canonical project-management state. Live GitHub/code/tests are authoritative for current code state; committed immutable experiment artifacts are authoritative for historical experiment facts. This tracker does not convert engineering verification into external/customer/commercial validation.

Status date: 2026-09-28

## Current control state

- **Strategic thesis:** `NARROWED — bounded inference-change assurance`
- **Commercialization track:** `STARTED — model/provider migration assurance as the first commercial wedge`\n- **Commercial Phase 1:** product thesis frozen in `docs/21_COMMERCIAL_PRODUCT_THESIS.md`\n- **Commercial Phase 2:** `ChangeRequest v1` implemented on the commercialization branch; CI verification pending\n- **Commercial Phase 3:** `DecisionContract v1` + Change Gate adapter implemented on the commercialization branch; CI verification pending
- **Current phase:** `Task 5 — Comparative External Decision-Value Pilot`
- **Current main HEAD before commercialization work:** `156723973661feb4b437f2cd5cf83b15a144c95d`
- **Current HEAD CI:** `#242` / run `36132182834` — `CANCELLED` after waiting for the self-hosted runner; no CI verification claim
- **Latest code-bearing engineering-verified anchor:** `3ca56334d5136c58853554e9cbcf078761ba7160`
- **Latest code-bearing verified CI:** `#210` / run `34755267279` — `SUCCESS`
- **Current pilot-critical engineering:** Tasks 1–4 `COMPLETE / ENGINEERING_VERIFIED`
- **Task-5 preparation:** `STARTED`
- **Concrete pilot instance:** `NOT FROZEN`
- **Execution readiness:** `BLOCKED — EXTERNAL FACTS REQUIRED`
- **Pilot execution:** `NOT STARTED`
- **Provider/customer calls for Task 5:** `0`
- **Authorized Task-5 paid spend:** `$0`
- **External decision-value evidence:** `NOT_STARTED`
- **Customer validation:** `NOT_STARTED`
- **Commercial validation:** `NOT_STARTED`
- **Superseded Task-5 preparation PR:** `#44` — CLOSED / UNMERGED / SUPERSEDED / historical preparation context only
- **Main branch governance:** unprotected at the latest live GitHub metadata; repository ruleset access is currently blocked by GitHub plan/capability for this private repository
- **Next engineering action:** restore CI verification on current `main` with the trusted self-hosted runner.
- **Next validation/commercial action:** obtain one real consequential migration case, freeze one legitimate external instance, and test willingness-to-pay without weakening the frozen evidence requirements.

Canonical Task-5 preparation now has two explicit surfaces: `docs/18_TASK5_EXTERNAL_PILOT_ACQUISITION.md` for acquisition/qualification and `docs/19_TASK5_CANDIDATE_INTAKE_TEMPLATE.md` for fail-closed external-fact intake. They are preparation artifacts only and do not create an external owner, frozen workload, consent, calibrated evaluator, spend authorization, execution, or validation evidence. PR #44 is **CLOSED / UNMERGED / SUPERSEDED** and remains historical preparation context only; its disposition must not be treated as an executed or frozen pilot.

## Active readiness model

The project no longer uses current-state percentage estimates. Earlier percentages were planning heuristics without a measurement methodology and are retained only in Git history.

Current evidence states are categorical:

| Dimension | Current state | Meaning |
| --- | --- | --- |
| Pilot-critical engineering | `ENGINEERING_VERIFIED` | selected first-pilot path/contracts passed repository engineering checks |
| External provider evidence | mixed historical evidence | includes local telemetry and Mission 6B-OR isolated external execution |
| Comparative external decision-value evidence | `NOT_STARTED` | no real Task-5 instance executed |
| Customer validation | `NOT_STARTED` | no real customer/collaborator decision result |
| Commercial validation | `NOT_STARTED` | no buyer/commercial evidence |
| Production guarantee | `NOT_CLAIMED` | engineering/CI cannot establish this |

## Tasks 1–4

| Task | PR | Merge SHA | Current verified meaning | Boundary |
| --- | --- | --- | --- | --- |
| 1 | #28 | `887499e6c52276c847cc67b1439c25c953741a33` | `decision-evidence-completeness-v1` merged; post-merge CI #188 passed | representation completeness does not prove evidence strength |
| 2 | #41 | `a1b44337c4f5a4ebdd621b0a2deb56e34ba2e43d` | `comparative-external-pilot-v1` frozen; post-merge CI #190 passed | protocol does not create external facts or validation |
| 3 | #42 | `c0e6223e450c9a77d81579f25875a0dc375f1b39` | selected pilot path has authoritative run-evidence and migration-decision owners; post-merge CI #195 passed | generic repository-wide orchestration remains broader |
| 4 | #43 | `3ca56334d5136c58853554e9cbcf078761ba7160` | pilot evidence contract hardened; post-merge CI #210 passed | exact/acquisition/manifest contracts are prospective pilot-path contracts, not universal legacy migration |

Supported engineering statement:

> Pilot-critical engineering for the first comparative external pilot path is complete and engineering-verified.

Unsupported statement:

> Engineering is complete.

## Task 5

PR #44 (`Gate Task 5 concrete pilot instance freeze`) was a draft preparation artifact at head `39646b434a8f4dbe618b90a05effa0c0283703b2`. Its CI #211 passed, but canonical preparation ownership moved to docs 18/19 and the PR is **CLOSED / UNMERGED / SUPERSEDED**.

It does **not** establish a real external owner, frozen real workload, consent, owner-approved requirements, calibrated external evaluator, real strong comparator, paid-spend authorization, pilot execution, or customer/commercial validation.

A concrete Task-5 instance remains blocked until independently supplied facts satisfy the frozen protocol and contract.

## Pilot-authoritative implementation truth

The selected pilot path now includes:

- `application.services.benchmarking.run_evidence_service.persist_benchmark_run()` as the selected run report/segment/persistence owner;
- `application.services.benchmarking.migration_decision_service.decide_stored_change()` as the selected paired migration decision/report owner;
- paired provider/model migration semantics keyed by workload identity;
- durable provider attempts and fail-closed unknown-cost semantics;
- exact decimal-string pilot monetary evidence with exact aggregation/equality rules;
- pilot acquisition semantics split into measurement / collection / assignment;
- evaluator, pairing, comparator-parity, study-output, and semantics-ablation contracts;
- deterministic `pilot-evidence-manifest-v1`;
- non-inference OpenAI-compatible health checks with SDK automatic retries disabled.

Generic legacy surfaces still exist. `scripts/run_benchmark.py` and `benchmarking.harness.compare_reports()` remain legacy aggregate/reference paths and are not pilot-authoritative. Generic SQLite benchmark monetary fields still include float/`REAL` storage.

## Current issue triage snapshot

This table describes repository truth, not a mandate to implement every issue before Task 5.

| Issue | Classification | Current evidence | Remaining gap |
| --- | --- | --- | --- |
| #29 stale status docs | `IMPLEMENTED_PENDING_ACCEPTANCE_CHECK` in this reconciliation branch | root/status surfaces are being synchronized with Tasks 1–4 | merge/accept this focused docs PR |
| #30 package/CLI identity | `CLOSED / COMPLETED` | distribution=`inferenceledger`; canonical CLI=`inferenceledger smoke`; `inference-smoke` retained as a tested 0.1.x compatibility alias; internal import package/shim intentionally retained | no remaining accepted-scope gap; alias earliest removal is 0.2.0 after supported-consumer evidence permits it |
| #31 orchestration consolidation | `PARTIALLY_IMPLEMENTED` | PR #42 established one pilot-authoritative path; legacy `run_benchmark.py`/`compare_reports` remain | generic/reference-path consolidation if separately justified |
| #32 dependency reproducibility | `CLOSED / COMPLETED` | checked-in Python 3.12/macOS ARM64 constraints; pinned pip resolver; pre-install dependency-intent digest check; post-install exact-graph + `pip check`; documented regeneration procedure | no remaining accepted-scope gap; other platform-specific lock equivalence is outside this scoped CI contract |
| #33 main protection/runner trust | `STILL_OPEN` | CI permissions are conservative, but live `main` is unprotected | branch/ruleset governance + explicit trust-boundary documentation |
| #34 customer-workload evidence contract | `NOT_APPLICABLE` to open-issue triage | already CLOSED/completed by protocol work | concrete external instance belongs to Task 5, not issue #34 |
| #35 gateway-era module audit | `STILL_OPEN` | routing/batching/caching breadth remains | reachability/ownership classification; no feature expansion |
| #36 post-change revalidation | `STILL_OPEN` | no implemented post-change drift/revalidation contract | narrow future lifecycle contract; not first-pilot critical |
| #37 generic integrity manifest | `PARTIALLY_IMPLEMENTED` | deterministic pilot manifest exists and is tested | generic non-pilot decision-bundle scope remains unproven |
| #38 generic execution-evidence semantics | `PARTIALLY_IMPLEMENTED` | pilot contract has separate measurement/collection/assignment axes | canonical semantics across non-pilot evidence surfaces remain |
| #39 generic exact money | `PARTIALLY_IMPLEMENTED` | exact pilot surface exists; legacy benchmark SQLite still uses float/`REAL` | repository-wide authoritative monetary migration if justified |
| #40 billable health checks | `CLOSED / COMPLETED` | Acceptance audit on current `main` verified non-inference OpenAI-compatible metadata health checks, `max_retries=0`, fail-closed no-completion fallback, non-inference TGI/local vLLM health paths, and local-fake tests; acceptance comment recorded before closure | no remaining accepted-scope gap; future backends must preserve the non-inference/evidence-bearing invariant |

## Historical evidence — immutable

Historical outcomes are not regenerated or relabeled.

| Mission | Historical outcome | Current interpretation |
| --- | --- | --- |
| 3 | `ENGINEERING_VERIFIED` local LiteLLM/Ollama telemetry | local slice only; no cloud billing/production claim |
| 4 | `INCONCLUSIVE` | synthetic JSON-mode experiment; historical preregistration remains insufficient evidence |
| 5 | `INCONCLUSIVE` | published-reference IFStruct slice; Git-proven preregistration; both arms unusable under structure check |
| 5.1 | future-only absolute quality floor hardening | historical Missions 4/5 unchanged |
| 6A | `ENGINEERING_VERIFIED` protocol/docs only | zero provider calls; no billing validation |
| 6B-OR | `EXTERNALLY_EXECUTED / VALIDATED_MISMATCH` | R1 historical token-field mismatch; monetary R2–R5 exact match in isolated OpenRouter slice |
| 6C | `ENGINEERING_VERIFIED / POST-HOC` | semantic clarification only; 6B-OR is not relabeled |

Mission 6B-OR does not establish direct OpenAI billing truth, final invoice truth, production economics, customer value, or comparative decision-value superiority.

## Current blockers and uncertainty

### Task-5 execution blocker

The primary blocker is **external facts**, not missing pilot-critical engineering.

Before execution, a real instance still needs:

- real external accountable collaborator and migration decision owner;
- genuine migration decision;
- externally owned/approved workload with selection procedure, hash, version, cardinality, and critical segments;
- consent and privacy/retention rules;
- baseline/candidate systems;
- predeclared quality, reliability, latency, economic, and critical-segment requirements;
- calibrated evaluator with known-good/known-bad controls;
- strong conventional comparator and materially equivalent evidence access;
- acquisition/assignment semantics and retry/fallback evidence plan;
- explicit paid-spend ceiling if paid execution is required.

These values must not be fabricated from repository defaults.

### Separate repository debt

Remaining open generic/governance/maintainability issues in this range do not automatically become first-pilot blockers. Each must be justified against a concrete claim or external case before implementation.

## Product boundary guardrail

InferenceLedger is not primarily a generic inference gateway, generic router, generic evaluation platform, dashboard, universal billing platform, or provider leaderboard.

Decision Evidence Graph concepts remain derived representations, not the product thesis.

The strategic objective is to test incremental decision value against a strong conventional workflow, not to expand infrastructure by default.
