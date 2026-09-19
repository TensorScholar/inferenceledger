# Task 5 — External Pilot Acquisition and Qualification Package

**Canonical purpose:** acquire and qualify one legitimate external comparative pilot candidate without inventing external facts.  
**Protocol:** [Comparative External Decision-Value Pilot Protocol v1](./14_COMPARATIVE_EXTERNAL_PILOT_PROTOCOL.md)  
**Pilot evidence contract:** [Pilot Evidence Contract](./17_PILOT_EVIDENCE_CONTRACT.md)  
**Authoritative engineering path:** [Authoritative Pilot Decision Path](./16_AUTHORITATIVE_PILOT_DECISION_PATH.md)  
**Candidate intake:** [Task-5 Candidate Intake / Pre-Freeze Template](./19_TASK5_CANDIDATE_INTAKE_TEMPLATE.md)  
**Task-5 status at package creation:** preparation STARTED; concrete pilot NOT FROZEN; execution BLOCKED — EXTERNAL FACTS REQUIRED.  
**Provider/customer calls represented by this package:** 0.  
**Spend represented by this package:** $0.

## 1. What this package is

This is the canonical acquisition and qualification surface for the first Task-5 comparative external pilot.

It is intended for two uses:

1. explain the study to a real prospective collaborator without making a sales or readiness claim; and
2. determine, fail closed, whether the candidate can proceed toward a concrete pilot-instance freeze under the already-frozen protocol.

This package does not replace or amend the frozen protocol. If wording here conflicts with the protocol or pilot evidence contract, the frozen protocol/contract governs.

This package is not:

- a concrete pilot instance;
- evidence of consent, workload provenance, evaluator calibration, or spend authorization;
- an executed pilot;
- external decision-value evidence;
- customer validation;
- commercial validation;
- production-readiness evidence.

## 2. The question being tested

The first external pilot tests one narrow research question:

> Does explicit inference-specific evidence semantics improve consequential migration decisions versus a strong conventional workflow at acceptable decision coverage, effort, abstention, and delay?

The comparison must use a competent conventional workflow with materially equivalent access to the underlying evidence. The comparator is allowed to be strong, to use scripts/notebooks/spreadsheets/telemetry/evaluation/accounting/manual review, and to abstain when evidence is insufficient.

A weak comparator constructed to produce a favorable result is not admissible.

## 3. Candidate-facing explanation

InferenceLedger is preparing a research/validation pilot around one real inference migration decision. The pilot compares the decision produced with InferenceLedger's explicit evidence semantics against the decision produced by the collaborator's competent conventional process, while keeping the underlying evidence materially equivalent.

### What we need from a collaborator

The collaborator must be able to:

- identify one real, bounded migration decision they own, approve, or are operationally accountable for;
- provide or approve the workload selection procedure, provenance, consent, privacy/retention policy, and critical segments;
- freeze the incumbent baseline, candidate change, and decision requirements before claim-bearing execution;
- identify the conventional workflow that would otherwise be used for the decision;
- provide or approve an evaluator and calibration controls;
- participate in independent adjudication of disputed or ambiguous outcomes;
- approve acquisition/assignment/retry/fallback semantics and any required spend ceiling before paid execution.

The exact effort depends on the case. This package deliberately does not promise a fixed number of hours before the concrete workload and workflow are known.

### What the collaborator receives

Subject to what the evidence actually supports, the pilot is designed to produce:

- a reproducible decision bundle for the bounded migration;
- a study-level APPROVE, REJECT, or ABSTAIN result for each required workflow/decision unit;
- evidence and provenance records for the selected workload and execution evidence;
- quality, reliability, latency, and economic analysis against predeclared requirements;
- explicit representation of missing, unknown, unavailable, or incomparable evidence;
- comparator-relative decision-quality, coverage, effort, abstention, and delay analysis;
- a record of the independent adjudication and evidence-access-parity conditions.

These are study outputs, not promises of a favorable migration result or of product superiority.

### Privacy boundary

Raw customer prompts, responses, identifiers, proprietary documents, credentials, API keys, authorization headers, provider secrets, or regulated/sensitive payloads must not be casually committed to Git.

Raw/private evidence may remain in an approved private location. The committed evidence bundle may preserve identity and integrity through deterministic hashes, sizes, manifests, provenance metadata, and sanitized artifacts.

Ordinary repository CI must not depend on customer/provider secrets or place provider tokens in GitHub Actions merely to run the normal test suite.

## 4. Eligible collaborator

A candidate collaborator may be eligible when there is a real accountable technical decision owner and a consequential bounded inference change.

Examples of potentially eligible roles include:

- founder or technical founder who owns an actual inference workload and migration decision;
- ML platform engineer;
- AI infrastructure engineer;
- model-platform owner;
- inference/platform lead;
- technical decision owner responsible for a model, provider, routing, fallback, retry, or execution-policy migration.

Role title alone is insufficient. The person must genuinely own, approve, or be operationally accountable for the decision under study.

A paying customer is not required for this research milestone. A real external accountable collaborator is required.

## 5. What qualifies as a real migration decision

The decision must be one the external owner could actually approve, reject, defer, or constrain.

Eligible bounded changes include:

- current model → cheaper candidate model for a defined workload or segment;
- provider A → provider B for a defined workload;
- execution-policy change where quality, reliability, latency, or economics materially matter;
- routing-policy change;
- fallback-policy change;
- retry-policy change;
- another bounded inference change already covered by the frozen protocol.

The first pilot should remain within the existing product thesis: bounded inference-change assurance. Do not broaden it into a generic router benchmark, model leaderboard, billing product, dashboard evaluation, or general-purpose evaluation platform.

## 6. Ineligible cases

Classify the candidate as INELIGIBLE when a protocol-level disqualifier is present and cannot be corrected without changing the nature of the case.

Examples:

- the person only wants a demo and no consequential migration decision exists;
- the case is only a synthetic internal benchmark;
- no external accountable migration decision owner exists;
- requirements or thresholds would be selected retrospectively after results are visible;
- the workload lacks usable consent/provenance and no admissible sanitized/transformed alternative can preserve the decision-relevant properties;
- evidence-access parity between InferenceLedger and the conventional comparator cannot be maintained for the claim-bearing decision units;
- the comparator would be intentionally weakened or deprived of evidence a competent team would normally use;
- the only goal is a provider billing micro-test or universal billing claim;
- the proposed study would require rewriting or relabeling historical experiment outcomes.

A temporarily missing field is not automatically an ineligibility condition. Missing but potentially obtainable external facts are BLOCKED_MISSING_EXTERNAL_FACTS.

## 7. Qualification state machine

Use exactly one qualification outcome:

| State | Meaning | Allowed next action |
| --- | --- | --- |
| **BLOCKED_MISSING_EXTERNAL_FACTS** | The case may be eligible, but one or more required external facts, approvals, controls, privacy decisions, or parity conditions are missing or ambiguous. | Collect missing external facts. No concrete freeze and no claim-bearing execution. |
| **INELIGIBLE** | A protocol-level disqualifier prevents the case from supporting the intended Task-5 study. | Do not freeze or execute it as Task 5. |
| **ELIGIBLE_TO_PREPARE** | Required qualification facts are supplied well enough to prepare and validate one concrete pilot-instance specification. | Prepare the concrete instance, validate it against the protocol/contract, Git-lock it prospectively, then evaluate execution readiness. |

Fail-closed rule:

- any required value that is missing, ambiguous, assumed, scraped without approval, or internally invented keeps the candidate BLOCKED_MISSING_EXTERNAL_FACTS;
- any hard protocol disqualifier makes the candidate INELIGIBLE;
- ELIGIBLE_TO_PREPARE is not READY_TO_EXECUTE and is not evidence that a pilot instance has been frozen.

No numerical readiness score is used.

## 8. Minimum external facts required before a concrete freeze

The candidate intake must capture the fields below. The complete concrete pilot instance must satisfy the frozen protocol even where the runtime contract enforces only a subset structurally.

### 8.1 External identity, accountability, and consent

Required:

- organization identifier or owner-approved pseudonym;
- accountable decision-owner role;
- evidence that the owner owns, approves, or is operationally accountable for the migration decision;
- consent to use the selected workload under the declared retention/redaction policy;
- confirmation that requirements, critical segments, hard constraints, and practical margins were defined or approved before execution.

An approved pseudonym may protect identity; it does not remove the accountability or consent requirement.

### 8.2 Workload provenance and immutable identity

Required:

- workload source/provenance;
- prospective selection procedure;
- inclusion/exclusion criteria;
- workload version;
- item cardinality;
- immutable SHA-256 over the exact frozen bytes or approved private bytes;
- stable per-item workload identity;
- critical segments and segment-selection rules;
- raw/redacted/transformed classification;
- retention class;
- approved private raw location where PRIVATE_RAW_HASH_REFERENCED is used;
- transformation procedure and owner confirmation where a transformed workload is used.

The selected workload may not be changed after results are visible. A material correction requires a new pilot-instance revision and new claim-bearing execution.

### 8.3 Baseline, candidate, and exact change

Freeze:

- incumbent baseline identity and configuration;
- candidate identity and configuration;
- model/provider/gateway identities where applicable;
- generation settings;
- routing/execution policy;
- retry policy;
- fallback policy;
- pricing/accounting identity where relevant;
- the exact operational change the owner is considering.

### 8.4 Decision requirements and margins

Freeze before execution:

- absolute candidate-quality floor;
- permitted relative quality harm, if any;
- reliability/failure constraints;
- latency/SLO constraints and supported tail statistics;
- critical-segment hard constraints;
- economic requirement and accounting basis;
- currency;
- practical margins for harmful/unsupported approvals, correct approvals, unnecessary rejection, abstention/coverage, integration effort, evidence-collection effort, review effort, and decision delay;
- decision units and any justified statistical/interval method.

Cost savings may not compensate for an unacceptable hard quality, reliability, latency, or critical-segment regression.

### 8.5 Evaluator and independent adjudication

Freeze:

- evaluator identity;
- evaluator version;
- what the evaluator measures;
- evaluation population;
- known-good control with expected PASS;
- known-bad control with expected FAIL;
- calibration status PASSED before claim-bearing execution;
- missing-outcome policy;
- evaluator blinding where feasible;
- independent adjudication procedure.

Workflow decisions may not grade themselves.

### 8.6 Pairing, comparator, and evidence parity

Freeze:

- pairing key and duplicate/missing policy;
- competent strong-conventional workflow/tooling identity;
- its inputs and evidence surfaces;
- calculations and uncertainty treatment;
- segment analysis;
- manual-review steps;
- release/decision criteria;
- abstention behavior;
- explicit evidence-access-parity map against InferenceLedger.

For protocol v1, pairing is by workload_item_id and missing/duplicate outcomes fail closed.

A decision unit without materially equivalent evidence access cannot support a workflow-superiority claim.

### 8.7 Acquisition, assignment, and interleaving

Freeze independently for baseline and candidate:

- measurement semantics: OBSERVED or ESTIMATED;
- collection semantics: CONTROLLED_REPLAY, SHADOW, LIVE, or OFFLINE_IMPORT;
- assignment semantics: CONTROLLED or OBSERVATIONAL;
- randomization/interleaving procedure where applicable;
- randomization seed where applicable;
- treatment of missing executions and failed requests.

These axes must remain separate. An unexecuted or estimated candidate may not masquerade as observed provider execution.

### 8.8 Retry/fallback observation plan

Freeze:

- whether retry/fallback behavior is expected naturally or through a prospectively declared controlled reliability scenario;
- how every economically relevant provider invocation will remain attempt-visible or explicitly unknown;
- treatment of failed and retried attempts;
- treatment of ancillary billable calls;
- the rule that health checks are non-inference only for the pilot path.

If no genuine retry/fallback/failed potentially billable attempt occurs, the retry/fallback economics subclaim remains INCONCLUSIVE rather than being synthesized post hoc.

### 8.9 Economic accounting and spend authorization

Freeze:

- economic accounting basis;
- currency;
- pricing/rate semantics;
- authoritative exact decimal-string representation;
- no application rounding on the authoritative exact surface;
- exact aggregation/equality policy;
- billing/provenance source;
- explicit distinction among execution provider, gateway, pricing identity, billing source, provider ledger, and final invoice where relevant.

If paid execution is required, also freeze:

- authorization source;
- authorized currency;
- hard maximum spend ceiling;
- providers/accounts covered;
- whether retries, fallbacks, and ancillary billable attempts are included;
- stop behavior if the ceiling cannot be guaranteed.

Until explicit authorization exists, paid execution remains blocked. This package itself authorizes no spend.

### 8.10 Privacy, retention, and evidence locations

Freeze:

- workload retention class;
- raw provider evidence retention class;
- sanitized provider evidence policy;
- raw/private evidence location;
- sanitization/redaction policy;
- deterministic manifest version;
- the logical/hash references required to preserve identity and integrity without exposing protected content.

Sanitized committed artifacts require an explicit policy. A hash proves correspondence to bytes, not that the evidence is true or representative.

### 8.11 Analysis lock

Before the earliest included execution event, freeze:

- endpoint definitions;
- study decision mapping;
- hard constraints and practical margins;
- comparator workflow;
- evidence-access policy;
- independent adjudication rules;
- evaluator version;
- required workflows/ablations;
- randomization seed where applicable;
- planned statistical method;
- analysis exclusions and missing-outcome rules.

The required workflows remain FULL_INFERENCELEDGER, SEMANTICS_ABLATION, and STRONG_CONVENTIONAL.

## 9. Candidate intake is not the frozen pilot instance

The reusable intake template may contain NOT_SUPPLIED values while a candidate is being qualified.

A frozen pilot instance may not.

Do not create an executable pilot_contract by replacing unknown external facts with placeholders, assumptions, defaults, or invented values.

A concrete instance is admissible only after:

1. the external facts above are supplied/approved;
2. the instance satisfies the frozen protocol and runtime evidence contract;
3. workload identity/hash and retention are locked;
4. evaluator calibration has PASSED;
5. comparator parity is instantiated;
6. required spend is explicitly authorized, if any;
7. the concrete instance is committed and Git-proven before the first included execution event.

A material change after execution starts creates a new instance revision and requires new claim-bearing execution.

## 10. What InferenceLedger provides — and does not claim

InferenceLedger can structure the pilot around:

- reproducible evidence/provenance;
- explicit uncertainty and unknowns;
- quality/reliability/latency/economic constraints;
- attempt-chain visibility;
- workload pairing and critical segments;
- deterministic evidence-bundle integrity;
- comparative decision, coverage, effort, abstention, and delay analysis.

The study result may be APPROVE, REJECT, or ABSTAIN. The comparator may outperform, match, or differ from InferenceLedger. The protocol does not presuppose the outcome.

## 11. Disallowed claim inflation

One pilot does not automatically establish:

- production readiness or a production guarantee;
- product-market fit;
- generalized customer value;
- generalized provider billing truth;
- generalized provider-ledger or final-invoice truth;
- universal model superiority;
- universal provider superiority;
- universal routing/policy superiority;
- comparative superiority outside the actual decision units and parity conditions tested;
- broad customer validation;
- broad commercial validation.

Passing repository CI is engineering evidence only.

## 12. Historical evidence boundary

Historical experiment artifacts remain immutable.

Mission 6B-OR remains VALIDATED_MISMATCH. It must not be regenerated, relabeled, or reinterpreted as customer evidence, final-invoice/provider-ledger truth, or Task-5 decision-value validation.

Later semantic clarification does not retroactively change its preregistration chronology or result.

## 13. Outreach workflow for the repository owner

For each prospective collaborator:

1. send or summarize Sections 2–3 so the person understands the research question, effort, outputs, and privacy boundary;
2. confirm that a real bounded migration decision and accountable owner exist;
3. complete the candidate intake without inventing missing values;
4. apply the qualification state machine;
5. if BLOCKED_MISSING_EXTERNAL_FACTS, collect only the missing external facts;
6. if INELIGIBLE, do not force the case into the Task-5 protocol;
7. if ELIGIBLE_TO_PREPARE, prepare exactly one concrete instance and validate it against the frozen protocol/contract before any claim-bearing execution.

The objective is one legitimate pilot, not maximum candidate throughput.

## 14. Current repository boundary

Creating or completing this package does not advance Task 5 beyond preparation.

Until a real candidate supplies the required external facts and a concrete instance is prospectively frozen:

- Task-5 preparation: STARTED;
- concrete pilot instance: NOT FROZEN;
- execution readiness: BLOCKED — EXTERNAL FACTS REQUIRED;
- pilot execution: NOT STARTED;
- external decision-value evidence: NOT_STARTED;
- customer validation: NOT_STARTED;
- commercial validation: NOT_STARTED;
- authorized Task-5 paid spend: $0.
