# Comparative Pilot Implementation Gap Matrix

**Origin:** Task-2 planning artifact.  
**Protocol:** [`comparative-external-pilot-v1`](./14_COMPARATIVE_EXTERNAL_PILOT_PROTOCOL.md).  
**Current reconciliation date:** 2026-09-19.  
**Current pilot-critical engineering:** Tasks 1–4 `COMPLETE / ENGINEERING_VERIFIED`.  
**Concrete pilot execution:** `BLOCKED — EXTERNAL FACTS REQUIRED`.  
**Provider/customer calls represented by this document:** none.  
**Spend represented by this document:** `$0`.

## 1. Interpretation

This matrix was originally created at Task 2 to bound Tasks 3–4. Its original “P0 / must fix before execution” statements described the repository **before** PRs #42 and #43.

Those statements are historical planning evidence, not current blocker claims.

Current truth:

- Task 3 / PR #42 established one pilot-authoritative execution/import → compare → report path.
- Task 4 / PR #43 closed the pilot-specific evidence gaps required by the frozen protocol.
- The concrete pilot remains blocked because required external owner/workload/requirements/evaluator/comparator facts are not yet supplied.
- Generic repository-wide issues #31/#37/#38/#39 remain broader than their first-pilot implementations.

The purpose of this reconciliation is to prevent a reader from mistaking old Task-2 engineering gaps for current Task-5 blockers.

## 2. Historical Task-2 anchor

Task 2 started from main merge commit `887499e6c52276c847cc67b1439c25c953741a33`.

At that anchor:

- PR #28 decision-evidence completeness was merged and CI-verified;
- historical Missions 4/5 remained `INCONCLUSIVE`;
- Mission 6B-OR remained `VALIDATED_MISMATCH`;
- Mission 6C remained post-hoc engineering clarification;
- no external decision-owner/customer-workload decision-value evidence existed;
- commercial validation was `NOT_STARTED`.

That historical state remains valid for Task-2 chronology.

## 3. Current reconciliation of the gap matrix

| Pilot requirement | Current state | Current scope boundary | Required before execution? |
| --- | --- | --- | --- |
| Decision-evidence presence/completeness | **IMPLEMENTED / ENGINEERING_VERIFIED** — PR #28 | representation completeness does not imply evidence strength | satisfied |
| Real external decision owner + workload | **UNASSIGNED / EXTERNAL** | must be independently supplied; cannot be fabricated | **YES — BLOCKER** |
| Workload provenance/consent/freeze method | **METHOD FROZEN** — PR #41 | concrete owner/workload values still absent | **YES — external instance blocker** |
| Authoritative execution/import → compare → report path | **IMPLEMENTED / ENGINEERING_VERIFIED** — PR #42 | selected pilot path only; generic orchestration issue #31 remains | satisfied |
| Cross-provider/model/policy migration on selected path | **IMPLEMENTED on paired pilot path** — PR #42 | legacy aggregate `compare_reports` remains same-provider/reference behavior | satisfied for selected path |
| Exact/reconstructable monetary evidence | **IMPLEMENTED on prospective pilot path** — PR #43 | generic benchmark SQLite still has float/`REAL`; issue #39 remains partial | satisfied for pilot path |
| Currency/rates/rounding/equality policy | **CONTRACT IMPLEMENTED** — PR #43 | concrete accounting basis/currency still owner-approved instance data | engineering satisfied; external value still required |
| Retry/fallback attempt-chain visibility | **IMPLEMENTED on selected path** — PR #43 | genuine retry/fallback event must still occur to support that empirical subclaim | engineering satisfied |
| Ancillary health probes | **NON-INFERENCE on reference OpenAI-compatible path** — PR #43 | no claim that every possible provider ecosystem probe is free | engineering satisfied |
| Measurement vs estimated semantics | **IMPLEMENTED in pilot contract** — PR #43 | generic issue #38 remains broader | satisfied for pilot path |
| Replay/shadow/live/import semantics | **IMPLEMENTED in pilot contract** — PR #43 | concrete arm values must be frozen externally | engineering satisfied |
| Controlled vs observational assignment | **IMPLEMENTED in pilot contract** — PR #43 | concrete arm values must be frozen externally | engineering satisfied |
| Deterministic evidence-bundle manifest | **IMPLEMENTED: `pilot-evidence-manifest-v1`** — PR #43 | generic issue #37 remains broader | satisfied for pilot path |
| Historical bundles immutable | **PRESERVED / TESTED** | no retroactive regeneration/relabel | satisfied |
| Absolute candidate-quality floor | **IMPLEMENTED for future Change Gate paths** | concrete owner-approved floor still required | engineering satisfied; external value required |
| Critical-segment machinery | **IMPLEMENTED** | concrete owner-defined critical segments still required | engineering satisfied; external value required |
| Evaluator/version/positive-control contract | **IMPLEMENTED** — PR #43 | actual evaluator identity + passed calibration must be external/frozen | engineering satisfied; external value required |
| Pairing + missing-outcome policy | **IMPLEMENTED / FAIL_CLOSED** | concrete workload IDs must satisfy it | satisfied |
| Strong conventional comparator method | **FROZEN by protocol** | actual collaborator workflow remains unassigned | **YES — external instance blocker** |
| Evidence-access parity contract | **IMPLEMENTED/frozen** | must be operationally demonstrated in real pilot | external execution requirement |
| Independent reference adjudication | **METHOD FROZEN** | actual adjudication process/person remains unassigned | **YES — external instance blocker** |
| Harmful/unsupported/correct approval outputs | **IMPLEMENTED/frozen** | no real decision units yet | execution requirement |
| Abstention / decision coverage | **IMPLEMENTED/frozen** | no real decision units yet | execution requirement |
| Effort + decision-delay output contract | **IMPLEMENTED/frozen** | concrete capture procedure/margins still instance-specific | external instance requirement |
| Semantics ablation | **IMPLEMENTED for pilot study** — PR #43 | not a generic platform feature | satisfied for pilot path |
| Private/sanitized retention semantics | **IMPLEMENTED/frozen** | actual approved private location/consent remains external | external instance requirement |
| Spend ceiling / paid authorization | **NOT AUTHORIZED** | effective Task-5 paid ceiling is `$0` | **YES before any paid call** |
| Post-change drift/revalidation | **DEFERRED** — issue #36 | not first comparative-pilot critical | no |
| Generic graph infrastructure | **DO NOT BUILD** | not the thesis | no |
| Additional provider breadth | **DO NOT BUILD by default** | only add if concrete pilot requires | no |
| Learned/smart router | **DO NOT BUILD** | routing novelty is not the research question | no |
| Dashboard/UI | **DO NOT BUILD** | presentation does not establish decision value | no |
| Generalized eval framework | **OUT OF SCOPE** | consume/constrain evaluator evidence instead | no |
| Universal invoice platform | **OUT OF SCOPE** | pilot requires a declared accounting basis, not universal billing | no |

## 4. Task-3 boundary — historical plan and completion

Task 3 was intentionally **not** “refactor the repository.”

Its bounded goal was one selected pilot path with one semantic owner from execution/import through comparison and report.

PR #42 satisfied that boundary through:

1. a selected authoritative pilot path;
2. thin selected-path adapters;
3. paired migration semantics that do not inherit the legacy same-provider aggregate rule;
4. decision cost provenance derived from selected-path evidence metadata;
5. historical reader/artifact compatibility;
6. deterministic tests.

Generic repository-wide orchestration consolidation remains issue #31.

## 5. Task-4 boundary — historical plan and completion

Task 4 closed only evidence gaps required by the frozen protocol on the Task-3 path.

PR #43 implemented the prospective pilot contracts for:

1. exact monetary representation/persistence;
2. currency/rate/rounding/equality semantics;
3. retry/fallback/ancillary-attempt visibility or explicit unknown;
4. non-inference health checking on the reference OpenAI-compatible path;
5. separate measurement, collection, and assignment semantics;
6. deterministic pilot-bundle manifest;
7. evaluator/population/calibration record;
8. pairing/missing-outcome policy;
9. comparator evidence-parity record;
10. decision-quality/abstention/effort/delay outputs;
11. required semantics ablation.

This is not a claim that every legacy repository surface now uses those contracts.

## 6. Current execution-readiness checklist

### Engineering/protocol gates

- [x] decision-evidence completeness contract;
- [x] comparative pilot protocol frozen;
- [x] authoritative execution/import → compare → report path verified;
- [x] exact monetary persistence on that path;
- [x] retry/fallback attempt representation / explicit unknown semantics;
- [x] acquisition semantics represented separately;
- [x] evaluator/positive-control contract;
- [x] deterministic pilot integrity manifest;
- [x] decision/effort/delay output contract;
- [x] semantics ablation executable;
- [x] non-inference OpenAI-compatible health check.

### External-instance gates

- [ ] external accountable decision owner exists;
- [ ] consent/retention rules approved;
- [ ] workload frozen with hash/cardinality/selection procedure;
- [ ] baseline and candidate frozen;
- [ ] critical segments frozen;
- [ ] absolute quality floor and hard requirements frozen;
- [ ] strong comparator toolchain frozen;
- [ ] evidence-access parity plan instantiated;
- [ ] independent adjudication process frozen;
- [ ] evaluator identity/version and calibration evidence frozen;
- [ ] acquisition/assignment values frozen for both arms;
- [ ] retry/fallback observation plan approved;
- [ ] concrete pilot-instance spec Git-proven before execution;
- [ ] explicit spend ceiling authorized if any paid call is needed.

No unchecked external item may be invented internally or waived after results are visible.

## 7. Claim-to-evidence traceability

| Intended claim | Minimum protecting evidence |
| --- | --- |
| change satisfies specified economics | declared accounting basis, exact pilot money, complete/explicitly unknown attempt chain, manifest |
| change satisfies latency/reliability | acquisition semantics, attempt/failure coverage, pairing, segment coverage |
| candidate remains acceptably useful | owner quality floor, evaluator calibration, missing-outcome policy, critical segments |
| InferenceLedger made a better decision | strong comparator, evidence parity, independent adjudication, separate approval-error metrics, useful coverage |
| advantage comes from evidence semantics | semantics ablation with same underlying evidence/rules |
| workflow is practically better | integration/review effort, decision delay, useful approval coverage |
| result was prospectively specified | Git-proven protocol + concrete instance before execution |

## 8. Deferred generic backlog

The following remain separate through the first comparative pilot unless the external case proves them necessary:

- #30 package/CLI identity;
- #31 generic/reference orchestration consolidation beyond the selected path;
- #32 dependency locking/constraints;
- #33 branch/ruleset governance;
- #35 gateway-era module audit;
- #36 post-change revalidation;
- #37 generic non-pilot manifest;
- #38 generic non-pilot evidence-acquisition semantics;
- #39 generic monetary migration.

Broad infrastructure expansion remains unjustified without a concrete claim or experiment need.

## 9. Current next action

The next action after Tasks 1–4 is **not more pilot infrastructure**.

It is to obtain a real external collaborator case and freeze exactly one concrete Task-5 instance under the existing protocol.

External decision-value evidence, customer validation, and commercial validation remain `NOT_STARTED`.
