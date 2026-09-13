# Comparative External Decision-Value Pilot Protocol v1

**Protocol ID:** `comparative-external-pilot-v1`  
**Status:** `PROTOCOL_FROZEN / PILOT_INSTANCE_BLOCKED`  
**Protocol base:** `main` at `887499e6c52276c847cc67b1439c25c953741a33`  
**Scope:** comparative external decision-value study for one consequential inference migration  
**Provider calls in this protocol task:** none  
**Spend in this protocol task:** `$0`  

## 1. Purpose

This protocol freezes the methodology for the next major InferenceLedger validation milestone before any external pilot execution, provider spend, or customer/workload claim.

The study is designed to answer one narrow question:

> Does explicit inference-specific evidence semantics improve consequential migration decisions versus a strong conventional workflow at acceptable decision coverage, effort, abstention, and delay?

The intended product claim remains bounded:

> InferenceLedger determines whether a specific model, provider, or execution-policy change is supported against predeclared quality, reliability, latency, and economic requirements for a defined workload and accounting basis, and preserves a reproducible record of the evidence, uncertainty, and decision.

This protocol does **not** establish that claim. It defines the conditions under which an external pilot may test it.

## 2. Research hypothesis

For independently specified migration cases, InferenceLedger should reduce consequential false approvals or unsupported approvals versus a strong conventional workflow, preserve useful approvals, and keep evidence collection/review effort, abstention, and decision delay within predeclared limits.

Recording more evidence is a mechanism. Better decisions or materially lower decision effort is the outcome under test.

## 3. Pilot boundary

The first eligible pilot must concern a consequential inference change such as:

- moving a defined workload or segment to a cheaper model;
- changing provider for a defined workload;
- changing routing or fallback policy;
- changing execution mode where cost/SLO evidence matters.

The preferred first case is a **cheaper-model migration with genuine retry/fallback behavior**.

The pilot is not eligible if it is only:

- a synthetic internal benchmark;
- a public-reference workload with no external accountable decision owner;
- a generic router benchmark;
- a provider billing micro-test;
- a dashboard demonstration;
- a retrospective case whose requirements are chosen after results are visible.

## 4. External decision owner

A real external accountable collaborator must exist before a pilot instance can move from `BLOCKED` to `READY_TO_EXECUTE`.

The pilot instance must record, before execution:

- organization identifier or approved pseudonym;
- accountable role of the decision owner;
- statement that the decision owner owns, approves, or is operationally accountable for the workload/change decision;
- consent to use the selected workload under the declared retention/redaction rules;
- confirmation that workload requirements, critical segments, hard constraints, and practical margins were defined or explicitly approved by that owner before execution.

A paying customer is not required for this research milestone. An external accountable collaborator is required.

No repository document may describe an unassigned collaborator as a customer, pilot customer, design partner, or buyer.

## 5. Pilot-instance lock

This protocol freezes the method. It does **not** invent the external workload or thresholds.

Before any pilot execution or paid provider call, a concrete pilot-instance specification must be committed to Git with a clean worktree. The instance must fill every required field below. Missing required values block execution.

Required instance fields:

1. external decision-owner identity/role and consent metadata;
2. workload source, selection procedure, version, item count, immutable hash, and retention class;
3. baseline system identity;
4. candidate system identity;
5. exact change under consideration;
6. critical workload segments and segment selection rules;
7. absolute candidate-quality floor;
8. permitted relative quality harm, if any;
9. reliability constraints;
10. latency constraints and supported tail statistics;
11. economic accounting basis and currency;
12. exact monetary representation/equality policy used by the authoritative evidence path;
13. retry/fallback policy and how genuine attempt chains will be observed;
14. evaluator identity/version and positive controls;
15. pairing and missing-outcome rules;
16. strong-comparator workflow/tooling;
17. comparator evidence-access parity statement;
18. decision units;
19. primary and secondary endpoint margins;
20. abstention/coverage margin;
21. integration-effort, review-effort, and decision-delay limits;
22. execution collection mode and assignment semantics;
23. randomization/interleaving procedure and seed where applicable;
24. raw/private evidence location and sanitized committed evidence policy;
25. deterministic bundle-integrity manifest version;
26. spend ceiling and authorization if paid execution is required;
27. analysis lock and any planned ablations.

Values must be committed before the first execution event included in the pilot. A post-execution commit cannot retroactively establish preregistration.

## 6. Workload evidence contract

### 6.1 Admissible sources

An external pilot workload may be:

- a customer/collaborator production sample selected under a documented procedure;
- an externally owned evaluation set used for an actual deployment decision;
- a prospectively sampled production-like workload approved by the decision owner;
- a sanitized or transformed workload only when the transformation procedure is documented and the decision owner confirms that it preserves the decision-relevant properties.

A workload may not be described as representative merely because it is convenient or large.

### 6.2 Freeze and identity

Before execution, record:

- source and selection procedure;
- inclusion/exclusion criteria;
- immutable content hash;
- item cardinality;
- version identifier;
- stable per-item identity;
- segment tags used for decision analysis;
- whether prompts/inputs are raw, redacted, transformed, or synthetic substitutes.

The selected workload must not be changed after results are visible. Any correction requires a new pilot-instance revision and new execution.

### 6.3 Privacy and retention

Customer prompts, responses, identifiers, secrets, credentials, proprietary documents, or regulated data must not be casually committed to Git.

The pilot instance must classify artifacts as one of:

- `COMMITTED_SANITIZED`;
- `PRIVATE_RAW_HASH_REFERENCED`;
- `EXPLICITLY_UNAVAILABLE`.

Raw/private data may remain in an approved private location. The committed bundle must preserve deterministic hashes, byte sizes where appropriate, roles, acquisition times where chronology matters, and enough sanitized metadata to audit the decision without exposing protected content.

No secret, Authorization header, API key, customer identifier prohibited by consent, or raw sensitive payload may be committed.

## 7. Requirements and non-compensatory constraints

The external decision owner must define or approve the requirements before execution.

At minimum the pilot instance must contain:

- an **absolute candidate-quality floor**;
- reliability/failure constraints;
- latency/SLO constraints;
- economically meaningful accounting rules;
- critical-segment constraints;
- any relative non-regression margins.

Cost savings cannot compensate for an unacceptable quality, reliability, critical-segment, or SLO regression.

Relative non-regression is insufficient when both baseline and candidate can be unusable. Absolute usefulness must be represented where applicable.

If a required hard constraint lacks adequate evidence, the associated claim fails closed rather than being converted into an approval.

## 8. Evidence-acquisition semantics

The pilot must keep three independent semantic axes separate.

### 8.1 Measurement axis

- `OBSERVED`: derived from an actual execution/evidence source;
- `ESTIMATED`: modeled or inferred without direct measurement of the claimed quantity.

### 8.2 Collection axis

- `CONTROLLED_REPLAY`: frozen inputs intentionally executed for comparison;
- `SHADOW`: candidate executes alongside production-like traffic but does not serve the user-visible result;
- `LIVE`: execution occurs on the serving path;
- `OFFLINE_IMPORT`: pre-existing execution evidence is imported without new execution.

### 8.3 Assignment axis

- `CONTROLLED`: baseline/candidate assignment or replay is prospectively controlled;
- `OBSERVATIONAL`: evidence is observed from naturally occurring deployment traffic or historical records.

These axes must not be collapsed into one enum or one vague `classification` field.

An unexecuted candidate must never be represented as measured provider attempts, measured latency, observed failures, or billed cost.

Workload classification such as `CUSTOMER`, `PUBLISHED_REFERENCE`, or `SYNTHETIC` remains orthogonal to these acquisition semantics.

## 9. Baseline and candidate

The baseline must represent the actual incumbent or the decision owner's approved deployment baseline for the selected workload.

The candidate must represent the exact proposed change.

Both definitions must freeze:

- model/provider/gateway identities as applicable;
- execution policy;
- retry/fallback policy;
- generation settings;
- relevant routing configuration;
- pricing/accounting identity;
- evaluator version;
- environment identity sufficient to explain material differences.

Changing a material baseline/candidate parameter after seeing outcomes creates a new pilot-instance revision.

## 10. Genuine retry/fallback requirement

The target study must exercise attempt-chain economics rather than assuming every request is one successful call.

Before execution, the instance must declare whether retry/fallback behavior is expected to arise naturally or through a controlled, explicitly labeled fault/reliability scenario.

At least one included execution chain must contain a genuine retry, fallback, or failed billable/potentially billable attempt for the pilot to support a retry/fallback-economics claim.

If no such chain occurs:

- the broader migration decision may still be analyzed if otherwise valid;
- the retry/fallback subclaim is `INCONCLUSIVE`;
- no synthetic zero-cost retry/fallback evidence may be invented after the fact.

All economically relevant invocations, including ancillary inference-based probes, must be visible as attempts or explicitly unknown.

## 11. Economic accounting basis

The pilot instance must name the accounting basis actually being tested. Examples include provider-reported request charge, gateway-reported charge, exact reconstruction from observed usage plus frozen tariff, dedicated-key ledger delta, or another explicitly defined basis.

The following identities remain distinct unless evidence explicitly joins them:

- execution provider;
- gateway;
- requested model;
- upstream provider;
- pricing identity;
- billing source;
- provider ledger;
- final invoice.

Gateway accounting is not automatically upstream-provider billing. A provider ledger is not automatically a final invoice.

Unknown cost is not zero.

Failed/retried attempts are not automatically free.

Exact arithmetic does not prove that the chosen economic surface is semantically the correct charge.

The authoritative pilot path must preserve exact/reconstructable monetary values across serialization and persistence, with currency, rates, rounding, aggregation, equality/tolerance policy, and legacy-float boundaries declared before execution.

## 12. Quality/evaluator contract

Quality evidence may come from:

- deterministic validators;
- an external evaluator owned by the collaborator;
- human adjudication;
- an LLM-based evaluator only with an explicit versioned contract and calibration evidence;
- a combination of the above.

The instance must record:

- evaluator identity/version;
- what the score/pass means;
- positive controls or known-good/known-bad calibration items;
- segment coverage;
- missing-outcome policy;
- pairing rules;
- whether evaluators were blind to baseline/candidate identity where feasible;
- independent adjudication procedure for ambiguous or disputed outcomes.

A field named `quality` is not sufficient evidence by itself.

## 13. Decision units

The pilot must predeclare its decision units.

Preferred design for a single external migration is a set of meaningful segment-level or policy-level decision cases plus one aggregate deployment decision. Each unit must correspond to a real decision the owner could act on.

Artificially splitting one workload into many pseudo-independent units solely to increase sample size is prohibited.

The report must distinguish descriptive counts from inferential claims when decision units are dependent or few.

## 14. Strong conventional comparator

The comparator must be strong enough that defeating it would be meaningful.

It may use the organization's normal combination of:

- gateway/provider logs;
- evaluator outputs;
- billing/cost exports;
- tracing/observability data;
- spreadsheets;
- notebooks/scripts;
- documented release criteria;
- uncertainty calculations;
- segment analysis;
- manual review.

The comparator is allowed to be competent. It must not be intentionally deprived of retries/fallbacks, segments, uncertainty, absolute quality floors, or raw evidence that a capable team would normally inspect.

The comparator may abstain when evidence is insufficient.

The comparator must **not** use InferenceLedger's semantic-completeness validator or another hidden copy of the treatment under test.

## 15. Evidence-access parity

Information advantage and workflow advantage must not be confused.

For every decision unit, InferenceLedger and the comparator must receive access to materially equivalent underlying evidence.

If InferenceLedger obtains an evidence surface from an adapter, the comparator must receive either:

- the same upstream source; or
- an exported equivalent containing the same substantive information.

If equivalent evidence access cannot be established, that unit cannot support a superiority claim. It may still be reported as an integration case.

Evidence-access differences must be logged explicitly.

## 16. Decision vocabulary

Each workflow must emit exactly one primary decision per unit:

- `APPROVE` — evidence supports the change against the preregistered requirements;
- `REJECT` — evidence supports that one or more hard requirements are violated;
- `ABSTAIN` — evidence is insufficient, incomparable, or semantically invalid for approval/rejection.

InferenceLedger may internally retain richer `SHIP / REVIEW / NO-GO / INCONCLUSIVE` semantics, but the comparative study must map them prospectively and deterministically to the three study-level outcomes.

The mapping must be frozen in the pilot instance before execution.

## 17. Independent reference adjudication

Workflow decisions cannot grade themselves.

The pilot instance must define an independent reference-adjudication process based on:

- the preregistered owner requirements;
- the frozen evidence set;
- deterministic constraints where available;
- independent human/technical adjudication for unresolved semantic questions.

The reference adjudicator should be blinded to which workflow produced which decision where feasible.

Reference outcomes:

- `SUPPORTED`;
- `UNSUPPORTED_HARM`;
- `INSUFFICIENT_EVIDENCE`;
- `UNRESOLVED`.

`UNRESOLVED` cases remain visible and are not silently counted as wins for either workflow.

## 18. Primary decision-quality endpoints

Measure separately; never collapse into one opaque score.

### 18.1 Harmful approval

A workflow emits `APPROVE` and the reference outcome is `UNSUPPORTED_HARM` because a hard quality, reliability, latency, critical-segment, or valid economic requirement is violated.

### 18.2 Unsupported approval

A workflow emits `APPROVE` when a required claim depends on missing, explicitly unavailable, semantically incomparable, or otherwise insufficient evidence, even if later outcomes happen to be favorable.

### 18.3 Correct approval

A workflow emits `APPROVE` and the reference outcome is `SUPPORTED`.

### 18.4 Unnecessary rejection

A workflow emits `REJECT` while the reference outcome is `SUPPORTED`.

### 18.5 Abstention

A workflow emits `ABSTAIN`.

### 18.6 Decision coverage

`non_abstaining_units / adjudicable_units`.

A system that avoids all harmful approvals by abstaining on everything has not demonstrated useful assurance.

## 19. Effort and delay endpoints

Measure independently for each workflow:

- integration/setup effort;
- active evidence-collection effort;
- active analyst/reviewer effort;
- elapsed decision delay from evidence availability to frozen decision;
- number of manual semantic reconciliations;
- number of missing/incomparable evidence surfaces discovered before final decision.

Automation runtime alone is not the same as human effort.

The pilot instance must define how time is captured and what activities are excluded.

## 20. Planned ablations

The minimum ablation set is:

1. **Full InferenceLedger** — current semantic contracts and fail-closed evidence handling.
2. **Semantics-ablation** — preserve the same underlying evidence and high-level decision rules but remove or bypass InferenceLedger-specific completeness/comparability enforcement that is under test.
3. **Strong conventional workflow** — the independently specified comparator.

The semantics ablation exists to test whether the claimed value comes from explicit evidence semantics rather than merely from stricter thresholds or access to more data.

Do not add a large ablation suite unless the pilot has enough decision units to interpret it.

## 21. Analysis lock and anti-leakage rules

Before execution, freeze:

- endpoint definitions;
- decision mapping;
- hard constraints;
- practical margins;
- comparator workflow;
- evidence-access policy;
- adjudication rules;
- evaluator version;
- ablations;
- any randomization seed;
- any planned statistical method.

After execution begins:

- do not tune thresholds to obtain a favorable result;
- do not replace failed workload items;
- do not remove inconvenient retry/fallback attempts;
- do not redefine an evidence field to repair a mismatch;
- do not convert missing evidence to zero;
- do not relabel the frozen historical outcome.

Any post-hoc analysis must be clearly labeled `POST-HOC` and must not replace the preregistered result.

## 22. Statistical policy

The pilot must not promise significance it cannot support.

For binary harm/approval endpoints, the pilot instance must predeclare exact or otherwise justified interval methods and the minimum number of decision units/events required for any inferential claim.

For continuous effort/delay endpoints, the instance must predeclare the summary/interval method and whether paired analysis is valid.

If the study contains too few independent decision units, report descriptive evidence and classify superiority as `INCONCLUSIVE` rather than manufacturing statistical certainty.

No post-hoc epsilon, confidence level, minimum sample size, or stopping rule may be selected after outcomes are visible.

## 23. Outcome classification

The final pilot must use one of the following top-level research classifications.

### `DECISION_VALUE_SUPPORTED`

May be used only when all of the following hold under the preregistered margins:

- InferenceLedger has no increase in harmful approvals versus the strong comparator;
- it prevents at least one consequential harmful or unsupported approval that the comparator makes, with adjudication supporting the distinction;
- useful/correct approvals are not reduced beyond the preregistered margin;
- decision coverage/abstention is within the preregistered margin;
- integration/review effort and decision delay remain within preregistered limits;
- evidence-access parity holds for the supporting units;
- the advantage survives the planned semantics ablation in a way consistent with the research thesis.

### `EFFORT_ADVANTAGE_ONLY`

Decision quality is materially the same under the preregistered criteria, but InferenceLedger reduces integration/review effort or decision delay by the preregistered amount.

### `ECONOMICS_SUBSYSTEM_ADVANTAGE_ONLY`

The measurable advantage is confined to attempt-chain/economic reconciliation rather than broader migration-decision assurance.

### `NO_MEANINGFUL_ADVANTAGE`

InferenceLedger does not improve decision quality or effort meaningfully over the strong comparator, or any apparent win exists only against a weaker-than-preregistered workflow.

### `INCONCLUSIVE`

Use when evidence is insufficient, parity fails, adjudication remains unresolved, required margins were not locked, the study lacks enough decision opportunity to test the claim, or the observed data cannot support the target conclusion.

Negative and inconclusive results are valid outcomes and must narrow the thesis rather than automatically trigger more infrastructure work.

## 24. Pilot-level success/falsification interpretation

The result should guide strategy as follows:

- better harmful-approval control + useful coverage + acceptable effort → continue the narrow assurance thesis and seek replication;
- same decision quality but materially lower effort/delay → treat primarily as product/workflow engineering, narrow research novelty;
- benefit mainly from attempt-cost reconciliation → narrow toward the economics subsystem;
- advantage only versus an aggregate-only or intentionally weak comparator → drop the claimed differentiation;
- excessive abstention/adaptation or invalid approvals → reduce scope or pivot;
- insufficient evidence → report `INCONCLUSIVE`; do not expand scope automatically.

## 25. Integrity and reproducibility bundle

Before execution, the pilot must define a deterministic evidence bundle containing or referencing:

- pilot-instance spec;
- frozen workload identity and selection metadata;
- baseline/candidate config or immutable references;
- policy/requirements contract;
- evaluator version and calibration evidence;
- acquisition-semantics record;
- environment identity;
- raw/private artifact hash references;
- sanitized attempt/execution evidence;
- exact economic evidence;
- pairing/segment record;
- comparator inputs/outputs;
- InferenceLedger outputs;
- adjudication record;
- final decision report;
- deterministic integrity manifest.

Hashes prove correspondence to bytes. They do not prove truth, completeness, representativeness, or correct interpretation.

## 26. Chronology trust model

This protocol is method-level preregistration. Its Git merge commit must predate any pilot-instance execution.

A concrete pilot instance is not `GIT_PROVEN` merely because this method exists. The filled instance spec must itself be committed, pushed, and clean before the first included execution event.

Required chronology evidence for the instance:

- protocol version and commit SHA;
- instance-spec SHA-256;
- instance-spec commit SHA;
- clean-worktree verification;
- commit timestamp/reference;
- earliest included execution timestamp/reference;
- explicit boolean/derived conclusion that the committed instance predates execution.

If chronology cannot be proven, the pilot may still be analyzed, but no Git-proven preregistration claim is allowed.

## 27. Execution gate

A pilot instance is `READY_TO_EXECUTE` only when all are true:

- real external decision owner exists and has approved required values;
- workload and consent/retention contract are frozen;
- strong comparator is frozen;
- exact decision criteria/margins are frozen;
- evaluator/population record is trustworthy;
- one authoritative execution/import → comparison → report path is selected;
- exact monetary preservation exists on that path;
- retry/fallback/ancillary billable calls are visible or explicitly unknown;
- acquisition semantics are encoded separately;
- deterministic evidence-bundle integrity manifest exists;
- no unresolved pilot-critical semantic gap can silently convert unknown evidence into approval;
- any paid execution has an explicit user-authorized spend ceiling.

If any required gate is false, execution is `BLOCKED`.

## 28. Explicitly unassigned external values

At protocol freeze, the following are intentionally **UNASSIGNED** and must not be invented internally:

- external collaborator/customer identity;
- concrete customer workload;
- baseline/candidate systems for that collaborator;
- customer quality floor;
- customer SLO/reliability constraints;
- customer critical segments;
- customer accounting basis acceptance;
- practical superiority/non-inferiority margins;
- comparator toolchain used by that organization;
- provider spend authorization.

Their absence is not a defect in this protocol. It is the execution gate that prevents fabricated validation.

## 29. Claims this protocol can and cannot support

After this protocol is merged, supported claim:

> InferenceLedger has a Git-backed, prospectively defined methodology for a comparative external decision-value pilot and explicit execution gates that prevent an unassigned external case from being presented as validation.

Not supported by this protocol alone:

- customer usefulness;
- customer validation;
- provider billing truth;
- production readiness;
- comparative superiority;
- external validity of the product thesis;
- commercial validation;
- ROI or savings claims;
- `PILOT_VALIDATED` or `COMMERCIALLY_VALIDATED` status.

## 30. Stop rule for Task 2

Task 2 ends when this protocol and its implementation-gap matrix are Git-backed, reviewed, CI-verified, and merged.

Task 2 must stop before:

- any pilot/provider execution;
- any paid call;
- any customer solicitation represented as completed validation;
- implementation of Tasks 3–4;
- any readiness increase based solely on protocol existence.
