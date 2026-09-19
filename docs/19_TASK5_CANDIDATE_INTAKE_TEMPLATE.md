# Task 5 — Candidate Intake / Pre-Freeze Template

**Purpose:** collect external candidate facts required to decide whether a case may proceed toward a concrete Task-5 pilot freeze.  
**Canonical qualification package:** [Task-5 External Pilot Acquisition and Qualification Package](./18_TASK5_EXTERNAL_PILOT_ACQUISITION.md)  
**Frozen protocol:** [Comparative External Decision-Value Pilot Protocol v1](./14_COMPARATIVE_EXTERNAL_PILOT_PROTOCOL.md)  
**Evidence contract:** [Pilot Evidence Contract](./17_PILOT_EVIDENCE_CONTRACT.md)

> This file is a reusable intake template. It is not a customer-data dump, not a concrete pilot instance, not a pilot_contract, and not execution authorization.

## Template rules

- Keep an unknown external value as **NOT_SUPPLIED**.
- Do not infer, scrape, guess, or fabricate external facts.
- Do not replace missing consent, provenance, calibration, parity, or spend authorization with repository defaults.
- A completed intake can support qualification; it does not itself freeze the pilot.
- A frozen concrete instance may not contain placeholder values.
- Put protected/raw customer data outside Git unless the approved retention policy explicitly permits a sanitized committed artifact.
- Never place API keys, authorization headers, provider tokens, customer secrets, or raw sensitive payloads in this file.
- If this template is copied for a real candidate, store only information permitted by the approved consent/retention policy.

## 1. Intake control

- Intake identifier: **NOT_SUPPLIED**
- Intake owner/reviewer: **NOT_SUPPLIED**
- Intake revision: **NOT_SUPPLIED**
- Candidate qualification outcome: **BLOCKED_MISSING_EXTERNAL_FACTS**
- Qualification rationale: **NOT_SUPPLIED**
- Open external blockers: **NOT_SUPPLIED**
- Protocol ID: comparative-external-pilot-v1
- Evidence-contract version: pilot-evidence-contract-v1
- Manifest version: pilot-evidence-manifest-v1
- Concrete pilot instance created: **NO**
- Claim-bearing execution authorized: **NO**

Allowed qualification outcomes:

- ELIGIBLE_TO_PREPARE
- BLOCKED_MISSING_EXTERNAL_FACTS
- INELIGIBLE

## 2. External organization and accountable decision owner

- Organization identifier or approved pseudonym: **NOT_SUPPLIED**
- Accountable decision-owner role: **NOT_SUPPLIED**
- Does this person own, approve, or carry operational accountability for the migration decision?: **NOT_SUPPLIED**
- Evidence/attestation of that accountability: **NOT_SUPPLIED**
- Workload-use consent confirmed?: **NOT_SUPPLIED**
- Consent scope/reference: **NOT_SUPPLIED**
- Requirements approved before execution?: **NOT_SUPPLIED**
- Critical segments/hard constraints approved before execution?: **NOT_SUPPLIED**
- Practical decision margins approved before execution?: **NOT_SUPPLIED**

Reviewer gate:

- Real external accountable owner established?: **NOT_SUPPLIED**
- Consent acceptable for the proposed workload/evidence handling?: **NOT_SUPPLIED**

## 3. Real migration decision

- Decision statement in one sentence: **NOT_SUPPLIED**
- Why this is a consequential operational decision rather than a demo: **NOT_SUPPLIED**
- Incumbent system currently used or owner-approved baseline: **NOT_SUPPLIED**
- Candidate change under consideration: **NOT_SUPPLIED**
- Change category: **NOT_SUPPLIED**
- Owner action enabled by the result (approve/reject/defer/constrain): **NOT_SUPPLIED**

Permitted categories under the frozen scope include model change, provider change, routing/fallback/retry policy change, or another bounded execution-policy change covered by the protocol.

Reviewer gate:

- Is the change bounded by the current inference-change-assurance thesis?: **NOT_SUPPLIED**
- Is the case only a synthetic benchmark/demo/billing micro-test?: **NOT_SUPPLIED**
- Are thresholds being chosen prospectively rather than after results?: **NOT_SUPPLIED**

## 4. Workload provenance and freeze candidate

- Workload source/provenance: **NOT_SUPPLIED**
- Prospective selection procedure: **NOT_SUPPLIED**
- Inclusion criteria: **NOT_SUPPLIED**
- Exclusion criteria: **NOT_SUPPLIED**
- Workload version: **NOT_SUPPLIED**
- Item cardinality: **NOT_SUPPLIED**
- Immutable SHA-256: **NOT_SUPPLIED**
- Stable per-item identity scheme: **NOT_SUPPLIED**
- Expected pairing key: workload_item_id
- Critical segments: **NOT_SUPPLIED**
- Critical-segment selection rules: **NOT_SUPPLIED**
- Payload classification (raw/redacted/transformed): **NOT_SUPPLIED**
- Transformation procedure, if applicable: **NOT_SUPPLIED**
- Owner confirmation that any transformation preserves decision-relevant properties: **NOT_SUPPLIED**
- Workload retention class: **NOT_SUPPLIED**
- Approved private raw location, if required: **NOT_SUPPLIED**

Allowed retention values are:

- COMMITTED_SANITIZED
- PRIVATE_RAW_HASH_REFERENCED
- EXPLICITLY_UNAVAILABLE

Reviewer gate:

- Provenance usable?: **NOT_SUPPLIED**
- Selection procedure prospective and auditable?: **NOT_SUPPLIED**
- Immutable workload identity available before execution?: **NOT_SUPPLIED**
- Privacy/retention acceptable?: **NOT_SUPPLIED**

## 5. Baseline configuration

- Model identity: **NOT_SUPPLIED**
- Provider identity: **NOT_SUPPLIED**
- Gateway/execution stack identity: **NOT_SUPPLIED**
- Routing policy: **NOT_SUPPLIED**
- Retry policy: **NOT_SUPPLIED**
- Fallback policy: **NOT_SUPPLIED**
- Generation settings: **NOT_SUPPLIED**
- Pricing/accounting identity: **NOT_SUPPLIED**
- Environment/configuration identity needed to explain material differences: **NOT_SUPPLIED**

## 6. Candidate configuration

- Model identity: **NOT_SUPPLIED**
- Provider identity: **NOT_SUPPLIED**
- Gateway/execution stack identity: **NOT_SUPPLIED**
- Routing policy: **NOT_SUPPLIED**
- Retry policy: **NOT_SUPPLIED**
- Fallback policy: **NOT_SUPPLIED**
- Generation settings: **NOT_SUPPLIED**
- Pricing/accounting identity: **NOT_SUPPLIED**
- Environment/configuration identity needed to explain material differences: **NOT_SUPPLIED**

Reviewer gate:

- Exact baseline frozen?: **NOT_SUPPLIED**
- Exact candidate frozen?: **NOT_SUPPLIED**
- Exact operational delta unambiguous?: **NOT_SUPPLIED**

## 7. Quality and decision requirements

- Absolute candidate-quality floor: **NOT_SUPPLIED**
- Permitted relative quality harm, if any: **NOT_SUPPLIED**
- Reliability/failure constraint: **NOT_SUPPLIED**
- Latency/SLO constraints: **NOT_SUPPLIED**
- Supported tail statistic(s): **NOT_SUPPLIED**
- Critical-segment hard constraints: **NOT_SUPPLIED**
- Economic requirement: **NOT_SUPPLIED**
- Non-compensatory constraints confirmed?: **NOT_SUPPLIED**

Decision units and practical margins:

- Decision units: **NOT_SUPPLIED**
- Harmful-approval margin: **NOT_SUPPLIED**
- Unsupported-approval margin: **NOT_SUPPLIED**
- Correct-approval/useful-approval expectation: **NOT_SUPPLIED**
- Unnecessary-rejection margin: **NOT_SUPPLIED**
- Abstention/coverage margin: **NOT_SUPPLIED**
- Integration-effort limit/margin: **NOT_SUPPLIED**
- Evidence-collection-effort limit/margin: **NOT_SUPPLIED**
- Review-effort limit/margin: **NOT_SUPPLIED**
- Decision-delay limit/margin: **NOT_SUPPLIED**
- Planned interval/statistical method and minimum evidentiary conditions: **NOT_SUPPLIED**

Reviewer gate:

- Requirements owner-approved before execution?: **NOT_SUPPLIED**
- Cost prohibited from compensating for hard safety/quality/reliability/latency/segment failures?: **NOT_SUPPLIED**

## 8. Evaluator and calibration

- Evaluator identity: **NOT_SUPPLIED**
- Evaluator version: **NOT_SUPPLIED**
- What the evaluator measures: **NOT_SUPPLIED**
- Evaluation population: **NOT_SUPPLIED**
- Known-good control ID/reference: **NOT_SUPPLIED**
- Known-good expected result: PASS
- Known-good observed calibration result: **NOT_SUPPLIED**
- Known-bad control ID/reference: **NOT_SUPPLIED**
- Known-bad expected result: FAIL
- Known-bad observed calibration result: **NOT_SUPPLIED**
- Calibration status: **NOT_SUPPLIED**
- Missing-outcome policy: **NOT_SUPPLIED**
- Evaluator blinding procedure where feasible: **NOT_SUPPLIED**
- Independent adjudication procedure: **NOT_SUPPLIED**
- Independent adjudicator identity/role or selection procedure: **NOT_SUPPLIED**

Reviewer gate:

- Both known-good and known-bad controls present?: **NOT_SUPPLIED**
- Calibration PASSED before claim-bearing execution?: **NOT_SUPPLIED**
- Independent adjudication ready?: **NOT_SUPPLIED**

## 9. Pairing and missing outcomes

Protocol-v1 fixed semantics:

- Pairing key: workload_item_id
- Missing-outcome policy: FAIL_CLOSED
- Duplicate-identity policy: FAIL_CLOSED

Candidate-specific fields:

- How workload_item_id is assigned and preserved: **NOT_SUPPLIED**
- Treatment of missing executions: **NOT_SUPPLIED**
- Treatment of failed requests: **NOT_SUPPLIED**
- Evidence that baseline/candidate items can be paired consistently: **NOT_SUPPLIED**

## 10. Strong conventional comparator

- Comparator workflow/tooling ID: **NOT_SUPPLIED**
- Why this represents the competent workflow the team would otherwise use: **NOT_SUPPLIED**
- Inputs: **NOT_SUPPLIED**
- Telemetry/log evidence used: **NOT_SUPPLIED**
- Evaluation evidence used: **NOT_SUPPLIED**
- Cost/accounting evidence used: **NOT_SUPPLIED**
- Segment analysis: **NOT_SUPPLIED**
- Calculations/uncertainty treatment: **NOT_SUPPLIED**
- Manual-review steps: **NOT_SUPPLIED**
- Release/decision criteria: **NOT_SUPPLIED**
- Abstention behavior: **NOT_SUPPLIED**

The comparator may be strong. It must not use InferenceLedger's semantic-completeness validator or a hidden copy of the treatment under test.

## 11. Evidence-access parity

Protocol-v1 requirement:

- Parity requirement: MATERIAL_EQUIVALENCE_REQUIRED

Parity map:

| Evidence surface | InferenceLedger source/access | Comparator source/export equivalent | Materially equivalent? | Notes |
| --- | --- | --- | --- | --- |
| Workload identity/content | NOT_SUPPLIED | NOT_SUPPLIED | NOT_SUPPLIED | NOT_SUPPLIED |
| Provider attempt/failure/retry data | NOT_SUPPLIED | NOT_SUPPLIED | NOT_SUPPLIED | NOT_SUPPLIED |
| Quality/evaluator outputs | NOT_SUPPLIED | NOT_SUPPLIED | NOT_SUPPLIED | NOT_SUPPLIED |
| Reliability evidence | NOT_SUPPLIED | NOT_SUPPLIED | NOT_SUPPLIED | NOT_SUPPLIED |
| Latency evidence | NOT_SUPPLIED | NOT_SUPPLIED | NOT_SUPPLIED | NOT_SUPPLIED |
| Critical-segment evidence | NOT_SUPPLIED | NOT_SUPPLIED | NOT_SUPPLIED | NOT_SUPPLIED |
| Economic/accounting evidence | NOT_SUPPLIED | NOT_SUPPLIED | NOT_SUPPLIED | NOT_SUPPLIED |
| Other decision-relevant evidence | NOT_SUPPLIED | NOT_SUPPLIED | NOT_SUPPLIED | NOT_SUPPLIED |

Reviewer gate:

- Can materially equivalent evidence access be maintained for every claim-bearing decision unit?: **NOT_SUPPLIED**
- Any parity exception that would force a unit to be reported only as an integration case?: **NOT_SUPPLIED**

## 12. Acquisition semantics

### Baseline arm

- Measurement (OBSERVED / ESTIMATED): **NOT_SUPPLIED**
- Collection (CONTROLLED_REPLAY / SHADOW / LIVE / OFFLINE_IMPORT): **NOT_SUPPLIED**
- Assignment (CONTROLLED / OBSERVATIONAL): **NOT_SUPPLIED**

### Candidate arm

- Measurement (OBSERVED / ESTIMATED): **NOT_SUPPLIED**
- Collection (CONTROLLED_REPLAY / SHADOW / LIVE / OFFLINE_IMPORT): **NOT_SUPPLIED**
- Assignment (CONTROLLED / OBSERVATIONAL): **NOT_SUPPLIED**

Additional design:

- Interleaving/randomization applicable?: **NOT_SUPPLIED**
- Interleaving/randomization procedure: **NOT_SUPPLIED**
- Randomization seed: **NOT_SUPPLIED**
- Order/time-confounding control: **NOT_SUPPLIED**

Reviewer gate:

- Claim-bearing baseline evidence observed where required?: **NOT_SUPPLIED**
- Claim-bearing candidate evidence observed where required?: **NOT_SUPPLIED**
- Measurement, collection, and assignment semantics remain independent?: **NOT_SUPPLIED**

## 13. Retry/fallback and ancillary-call observation plan

- Genuine retry/fallback expected naturally or via prospectively declared controlled scenario?: **NOT_SUPPLIED**
- Retry/fallback observation procedure: **NOT_SUPPLIED**
- Failed-attempt observation procedure: **NOT_SUPPLIED**
- How every economically relevant provider invocation remains attempt-visible or explicitly unknown: **NOT_SUPPLIED**
- Treatment of ancillary potentially billable calls: **NOT_SUPPLIED**
- Health-check rule accepted as NON_INFERENCE_ONLY?: **NOT_SUPPLIED**
- If no retry/fallback event occurs, retry/fallback subclaim will remain INCONCLUSIVE?: **NOT_SUPPLIED**

## 14. Economic accounting basis

Candidate-specific values:

- Accounting basis: **NOT_SUPPLIED**
- Currency: **NOT_SUPPLIED**
- Billing/provenance source: **NOT_SUPPLIED**
- Pricing identity: **NOT_SUPPLIED**
- Rate semantics (EXACT_RATE_STRINGS / NOT_APPLICABLE_REPORTED_CHARGE): **NOT_SUPPLIED**
- Provider-ledger evidence, if claimed: **NOT_SUPPLIED**
- Final-invoice evidence, if claimed: **NOT_SUPPLIED**

Protocol-v1 authoritative representation:

- Representation: DECIMAL_STRING
- Application rounding: NONE
- Aggregation: EXACT_SUM
- Equality: EXACT_DECIMAL
- Legacy float role: DERIVED_NON_AUTHORITATIVE
- Unknown cost: not numeric zero

Reviewer gate:

- Accounting basis answers the actual owner decision question?: **NOT_SUPPLIED**
- Execution provider/gateway/pricing/billing identities kept distinct where necessary?: **NOT_SUPPLIED**

## 15. Spend authorization

This template does not authorize spend.

- Paid execution required?: **NOT_SUPPLIED**
- Authorization status: **NOT_SUPPLIED**
- Authorization source: **NOT_SUPPLIED**
- Authorized currency: **NOT_SUPPLIED**
- Hard maximum spend ceiling: **NOT_SUPPLIED**
- Providers/accounts covered: **NOT_SUPPLIED**
- Retries/fallbacks included in ceiling?: **NOT_SUPPLIED**
- Ancillary billable attempts included in ceiling?: **NOT_SUPPLIED**
- Stop behavior if ceiling cannot be guaranteed: **NOT_SUPPLIED**

Reviewer gate:

- If any paid call is required, is an explicit hard ceiling authorized?: **NOT_SUPPLIED**

## 16. Privacy, retention, and committed evidence

- Workload retention class: **NOT_SUPPLIED**
- Raw provider evidence retention class: **NOT_SUPPLIED**
- Sanitized provider evidence committed?: **NOT_SUPPLIED**
- Sanitization/redaction procedure: **NOT_SUPPLIED**
- Approved private raw evidence location: **NOT_SUPPLIED**
- Hash/size references for private evidence planned?: **NOT_SUPPLIED**
- Customer identifiers allowed in committed artifacts?: **NOT_SUPPLIED**
- Other prohibited data categories: **NOT_SUPPLIED**
- Manifest version: pilot-evidence-manifest-v1
- Ordinary CI requires customer/provider secrets?: **NO**

Reviewer gate:

- Raw prompts/responses/secrets excluded from casual Git commits?: **NOT_SUPPLIED**
- Sanitized committed evidence policy explicit?: **NOT_SUPPLIED**
- Private/raw evidence location approved?: **NOT_SUPPLIED**

## 17. Study workflows and analysis lock

Protocol-v1 required workflows:

- FULL_INFERENCELEDGER
- SEMANTICS_ABLATION
- STRONG_CONVENTIONAL

Protocol-v1 study mapping:

- SHIP → APPROVE
- NO_GO → REJECT
- REVIEW → ABSTAIN
- INCONCLUSIVE → ABSTAIN

Pre-execution analysis lock:

- Endpoint definitions frozen?: **NOT_SUPPLIED**
- Hard constraints frozen?: **NOT_SUPPLIED**
- Practical margins frozen?: **NOT_SUPPLIED**
- Comparator workflow frozen?: **NOT_SUPPLIED**
- Evidence-access policy frozen?: **NOT_SUPPLIED**
- Adjudication rules frozen?: **NOT_SUPPLIED**
- Evaluator version frozen?: **NOT_SUPPLIED**
- Randomization seed frozen where applicable?: **NOT_SUPPLIED**
- Planned statistical method frozen?: **NOT_SUPPLIED**
- Post-hoc analysis labeling rule accepted?: **NOT_SUPPLIED**

## 18. Reviewer qualification summary

### Hard disqualifier check

- No real accountable external decision owner: **NOT_SUPPLIED**
- Demo/synthetic-only case: **NOT_SUPPLIED**
- Retrospective threshold selection: **NOT_SUPPLIED**
- Unusable consent/provenance: **NOT_SUPPLIED**
- Comparator intentionally weakened: **NOT_SUPPLIED**
- Evidence parity impossible for claim-bearing units: **NOT_SUPPLIED**
- Case outside bounded inference-change scope: **NOT_SUPPLIED**

### Missing-facts check

List every unresolved external blocker:

- **NOT_SUPPLIED**

### Qualification decision

- Final qualification state: **BLOCKED_MISSING_EXTERNAL_FACTS**
- Reviewer rationale: **NOT_SUPPLIED**
- Eligible to prepare a concrete pilot-instance specification?: **NO — UNTIL REVIEWED COMPLETE**
- Concrete pilot instance frozen?: **NO**
- Claim-bearing execution allowed?: **NO**
- Paid execution authorized by this intake?: **NO**

## 19. Freeze handoff checklist

Only after the qualification review reaches ELIGIBLE_TO_PREPARE:

- [ ] all required external facts have real, approved values;
- [ ] no NOT_SUPPLIED value remains in any required concrete-instance field;
- [ ] owner/accountability and consent are evidenced;
- [ ] workload identity/hash/cardinality/selection procedure are frozen;
- [ ] baseline/candidate/exact change are frozen;
- [ ] quality/reliability/latency/economic/segment requirements are frozen;
- [ ] evaluator controls are present and calibration is PASSED;
- [ ] comparator is competent and evidence-access parity is instantiated;
- [ ] acquisition/assignment/randomization semantics are frozen;
- [ ] retry/fallback observation plan is frozen;
- [ ] privacy/retention/evidence locations are approved;
- [ ] paid spend has an explicit ceiling if paid calls are required;
- [ ] analysis lock is complete;
- [ ] the concrete pilot contract passes its parser/contract checks;
- [ ] the concrete instance is committed and Git-proven before the earliest included execution event.

Completing this checklist prepares a concrete freeze. It does not manufacture a pilot result.
