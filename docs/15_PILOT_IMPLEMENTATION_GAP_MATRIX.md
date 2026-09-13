# Comparative Pilot Implementation Gap Matrix

**Status:** Task 2 planning artifact.  
**Protocol:** [`comparative-external-pilot-v1`](./14_COMPARATIVE_EXTERNAL_PILOT_PROTOCOL.md).  
**Execution:** blocked until pilot-critical gaps marked `MUST FIX BEFORE EXECUTION` are closed on one authoritative path.  
**Provider calls in this task:** none.  
**Spend in this task:** `$0`.

## 1. Purpose

This matrix converts the comparative-pilot protocol into a bounded engineering plan. It exists to prevent two failure modes:

1. running an external pilot before the evidence path can support the intended claim; and
2. overbuilding generic infrastructure that is not required by the next experiment.

Every engineering item must answer:

> What specific pilot claim or experimental validity condition does this work enable or protect?

If the answer is only future flexibility, broader provider coverage, architectural neatness, or graph completeness, the item is deferred.

## 2. Current anchor

Task 2 starts from `main` merge commit:

`887499e6c52276c847cc67b1439c25c953741a33`

At this anchor:

- PR #28 decision-evidence completeness is merged and CI-verified;
- historical Missions 4/5 remain `INCONCLUSIVE`;
- Mission 6B-OR remains `VALIDATED_MISMATCH`;
- Mission 6C remains post-hoc engineering clarification;
- no external decision-owner/customer-workload decision-value evidence exists;
- commercial validation remains `NOT_STARTED`.

## 3. Gap matrix

| Pilot requirement | Current state | Backlog/owner | Pilot priority | Required before execution? | Why it matters |
| --- | --- | --- | --- | --- | --- |
| Decision-evidence presence/completeness | **Implemented / ENGINEERING_VERIFIED** in PR #28 | merged PR #28 | DONE | Yes, satisfied | Prevents silent absence from being promoted to a complete decision artifact. |
| Real external decision owner + workload | **UNASSIGNED** by design | issue #34 + future external collaborator | EXTERNAL GATE | **Yes** | Without an accountable owner/workload the pilot cannot test customer/external decision value. |
| Customer-workload provenance/consent/freeze contract | **Method defined by protocol v1; concrete instance unassigned** | issue #34 | TASK 2 / EXTERNAL GATE | **Yes** | Prevents retrospective workload selection and fabricated customer claims. |
| One authoritative execution/import → compare → report path | **Not yet guaranteed**; semantic drift exists across orchestration/report paths | issue #31 | TASK 3 — P0 | **Yes** | The pilot cannot compare workflows credibly if execution, comparison, and report layers disagree about provider migration, cost, or evidence meaning. |
| Cross-provider/model/policy migration supported on selected path | **Partially present** in paired migration logic; legacy same-provider path still conflicts | issue #31 | TASK 3 — P0 | **Yes for chosen pilot change** | The selected migration must be representable without falling back to a contradictory legacy comparator. |
| Exact/reconstructable monetary evidence | **Not generic end-to-end**; core still uses float/SQLite REAL in important paths; Mission 6B-OR used stronger Decimal semantics locally | issue #39 | TASK 4 — P0 | **Yes** | The comparative economic claim must not depend on binary-float drift or post-hoc tolerances. |
| Currency/rates/rounding/equality policy | **Not one canonical generic contract** | issue #39 + pilot instance | TASK 4 — P0 | **Yes** | Exact arithmetic is meaningful only when units and comparison rules are fixed prospectively. |
| Retry/fallback attempt-chain visibility | **Substantial attempt evidence exists**, but the pilot must prove all relevant invocations are visible on the authoritative path | issue #31 plus existing attempt model | TASK 3/4 — P0 | **Yes** | The flagship pilot explicitly targets genuine retry/fallback behavior; hidden attempts invalidate cost/reliability conclusions. |
| Ancillary billable health probes visible or non-billable | **Known static gap**: inference health check can return only bool while potentially billable | issue #40 | TASK 4 — P0 | **Yes if path can invoke it; otherwise must be structurally excluded and proven** | A billable probe cannot disappear outside the economic ledger. |
| Acquisition semantics: measured vs estimated | **Strategy defined; no canonical top-level contract on decision artifact** | issue #38 | TASK 4 — P0 | **Yes** | Prevents estimated counterfactuals from being reported as measured execution. |
| Acquisition semantics: replay/shadow/live/import | **Not canonical** | issue #38 | TASK 4 — P0 | **Yes** | Collection mode changes what latency/reliability/customer-path claims are valid. |
| Assignment semantics: controlled vs observational | **Not canonical** | issue #38 / pilot protocol | TASK 4 — P0 | **Yes** | Prevents causal language from observational evidence. |
| Deterministic evidence-bundle integrity manifest | **Experiment-specific precedent exists; no generic bundle manifest** | issue #37 | TASK 4 — P0 | **Yes** | Reviewers must be able to verify exact workload/spec/report/private-hash correspondence without repository archaeology. |
| Historical bundles immutable | **Strong existing invariant and tests** | preserve across #31/#37/#38/#39/#40 | P0 invariant | **Yes** | Task 3/4 must not retroactively rewrite Missions 4–6C. |
| Absolute candidate-quality floor | **Implemented for future Change Gate paths** | PR #24 | DONE / integrate | **Yes** | Relative non-regression alone can approve two unusable arms. |
| Critical-segment constraints | **Segment machinery exists; external critical segments unassigned** | pilot instance + authoritative path | TASK 3/4 | **Yes** | Aggregate improvements cannot compensate for failures in owner-defined critical cohorts. |
| Evaluator version + positive controls | **Partial mechanics exist; no external pilot evaluator record yet** | pilot-specific work | TASK 4 — P0 | **Yes** | A quality score is not trustworthy without semantics/calibration/coverage. |
| Pairing + missing-outcome policy | **Strong internal mechanics exist**; external pilot policy still must be frozen | pilot instance + existing paired comparison | TASK 4 integration | **Yes** | Missing candidate outcomes cannot be dropped to make quality/reliability look better. |
| Strong conventional comparator definition | **Method frozen in protocol; concrete toolchain unassigned** | pilot instance | EXTERNAL/TASK 2 gate | **Yes** | A weak comparator would not test product differentiation. |
| Evidence-access parity between workflows | **Method frozen; operational implementation not yet exercised** | pilot instance + pilot harness/process | TASK 4 / experiment design | **Yes** | Prevents an information-access advantage from being mislabeled a semantic-workflow advantage. |
| Independent reference adjudication | **Method frozen; external adjudicator/process unassigned** | pilot instance | EXTERNAL/TASK 4 | **Yes** | Workflows cannot grade their own decisions. |
| Harmful/unsupported/correct approval metrics | **Defined prospectively in protocol** | pilot analysis implementation | TASK 4 | **Yes** | These are the primary decision-value outcomes. |
| Abstention/decision coverage | **Defined prospectively in protocol** | pilot analysis implementation | TASK 4 | **Yes** | A workflow must not “win” by abstaining on everything. |
| Integration/review effort + decision delay capture | **Defined conceptually; instrumentation/process not yet frozen for a concrete pilot** | pilot instance | TASK 4 | **Yes for product-effort claim** | Decision quality alone does not establish workflow value if burden is unacceptable. |
| Semantics ablation | **Defined prospectively; not implemented as a generic platform feature** | pilot-specific analysis | TASK 4 | **Yes for research novelty claim** | Tests whether benefit comes from evidence semantics rather than stricter policy or more data. |
| Raw/private evidence retention boundary | **Strong experiment-specific precedent; customer-specific consent/location unassigned** | issue #34 + pilot instance | TASK 2 / EXTERNAL GATE | **Yes** | Protects customer data while preserving integrity references. |
| Spend ceiling/paid execution authorization | **No authorization for this future pilot** | user + pilot instance | EXTERNAL GATE | **Yes before any paid call** | Protocol existence is not spend authorization. |
| Post-change drift/revalidation | **Deferred** | issue #36 | DEFER | No for first comparative pilot | Useful later, but does not answer the first decision-value experiment. |
| Generic graph/Decision Evidence Graph engine | **Not required** | none / explicitly deferred | DO NOT BUILD | No | A graph representation is not the thesis and does not improve this pilot by itself. |
| Additional providers for breadth | **Not required** | none | DO NOT BUILD | No | Provider count does not test incremental decision value. |
| Learned/smart router | **Not required; current quality estimate is heuristic** | none | DO NOT BUILD | No | Routing novelty is not the hypothesis under test. |
| Dashboard/UI | **Not required** | none | DO NOT BUILD | No | Presentation does not fix evidence validity. |
| Generalized eval framework | **Out of scope** | ProofDiff/external systems where appropriate | DO NOT BUILD | No | InferenceLedger should consume or constrain quality evidence, not become a generic eval product. |
| Universal invoice platform | **Out of scope** | none | DO NOT BUILD | No | The pilot needs an explicit accounting basis, not universal invoice ingestion. |

## 4. Exact Task 3 boundary

Task 3 is **not** “refactor the repository.”

Task 3 is complete when one selected pilot path has one semantic owner from execution/import through comparison and report.

Minimum Task 3 deliverables:

1. select the authoritative pilot path;
2. make scripts/CLI thin enough that the selected path cannot silently redefine provider, cost, pairing, or decision semantics;
3. remove/bypass the legacy same-provider-only contradiction for that path;
4. derive decision-report provenance from actual evidence metadata rather than hardcoded LiteLLM/local text;
5. preserve historical readers and artifact bytes;
6. add deterministic tests for the selected path only.

Task 3 should **not** include:

- package/CLI rename;
- all gateway-era cleanup;
- broad orchestration redesign;
- additional provider adapters;
- dashboard work;
- generic graph infrastructure.

## 5. Exact Task 4 boundary

Task 4 closes only the evidence gaps needed by the frozen protocol on the authoritative Task 3 path.

Minimum Task 4 deliverables:

1. exact monetary representation and persistence on the pilot path;
2. explicit currency/rate/rounding/equality semantics;
3. visible retry/fallback/ancillary billable attempts or explicit unknowns;
4. non-billable-by-construction or evidence-bearing health checks on any reachable pilot path;
5. separate measurement, collection, and assignment semantics;
6. deterministic generic pilot-bundle manifest;
7. evaluator/population/calibration record;
8. pairing/missing-outcome policy in the frozen pilot instance;
9. comparator evidence-parity record;
10. decision-quality, abstention, effort, and delay output contract;
11. the minimum semantics ablation required by the protocol.

Task 4 should be implemented narrowly enough that every change maps to a pilot validity condition above.

## 6. Execution readiness checklist

A concrete pilot remains `BLOCKED` until every item below is true:

- [ ] external accountable decision owner exists;
- [ ] consent/retention rules approved;
- [ ] workload frozen with hash/cardinality/selection procedure;
- [ ] baseline and candidate frozen;
- [ ] critical segments frozen;
- [ ] absolute quality floor and all hard margins frozen;
- [ ] strong comparator toolchain frozen;
- [ ] evidence-access parity plan frozen;
- [ ] independent adjudication process frozen;
- [ ] authoritative execution/import → compare → report path verified;
- [ ] exact monetary persistence verified on that path;
- [ ] retry/fallback and ancillary billable attempts visible or explicit unknown;
- [ ] acquisition semantics represented on both arms;
- [ ] evaluator positive controls/calibration recorded;
- [ ] deterministic integrity manifest implemented;
- [ ] decision/effort/delay endpoint capture verified;
- [ ] semantics ablation defined and executable;
- [ ] pilot-instance spec Git-proven before execution;
- [ ] explicit spend ceiling authorized if any paid call is needed.

No unchecked item may be silently waived after results are visible.

## 7. Claim-to-gap traceability

| Intended claim | Minimum protecting gaps |
| --- | --- |
| “The change satisfies the specified economic requirement.” | exact money, accounting basis, full attempt visibility, explicit unknown cost, manifest |
| “The change satisfies latency/reliability constraints.” | acquisition mode, attempt/failure coverage, pairing, segment coverage, authoritative path |
| “The candidate remains acceptably useful.” | absolute quality floor, evaluator semantics/calibration, missing-outcome policy, critical segments |
| “InferenceLedger made a better decision than the comparator.” | strong comparator, evidence parity, independent adjudication, harmful/unsupported approval metrics, coverage/abstention |
| “The advantage comes from evidence semantics.” | semantics ablation, same underlying evidence, same owner requirements, no threshold tuning |
| “The workflow is practically better.” | integration effort, review effort, decision delay, useful approval coverage |
| “The result was prospectively specified.” | Git-proven protocol + Git-proven concrete instance before execution |

## 8. Deferred backlog

The following should remain deferred through the first comparative pilot unless the concrete external case proves them necessary:

- issue #29 broad stale-doc cleanup beyond pilot-critical communication;
- issue #30 package/CLI identity rename;
- issue #35 broad gateway-era module audit;
- issue #36 lifecycle/post-change revalidation platform;
- extra providers or integrations not used by the pilot;
- generic provenance query language;
- graph database;
- signing/PKI for evidence bundles without a concrete threat model;
- generalized counterfactual simulator;
- broad dependency modernization unrelated to the pilot environment.

## 9. Task 2 completion criterion

Task 2 is complete when:

- the method protocol is Git-backed;
- this gap matrix is Git-backed;
- documentation index points to both;
- issue #34 acceptance criteria are represented by the protocol;
- the PR is semantically reviewed and CI-verified;
- the PR is merged and post-merge `main` CI passes;
- no provider/model/customer execution occurs;
- spend remains `$0`;
- external/customer/commercial readiness is unchanged.

The next action after Task 2 is **Task 3: make one pilot decision path authoritative**, not pilot execution.
