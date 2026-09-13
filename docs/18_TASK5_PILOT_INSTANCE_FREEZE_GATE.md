# Task 5 — Concrete Pilot Instance Freeze Gate

**Task:** 5 — comparative external decision-value pilot  
**Protocol:** `comparative-external-pilot-v1`  
**Evidence contract:** `pilot-evidence-contract-v1`  
**Manifest:** `pilot-evidence-manifest-v1`  
**Repository base:** `main` at `3ca56334d5136c58853554e9cbcf078761ba7160`  
**Status:** `INSTANCE_FREEZE_BLOCKED / EXTERNAL_FACTS_REQUIRED`  
**Execution status:** `BLOCKED`  
**Provider/model/customer calls in this freeze-gate task:** `0`  
**Spend in this freeze-gate task:** `$0`  
**Paid execution authorization:** `NOT_AUTHORIZED`  

## Purpose

This record starts Task 5 without fabricating an external collaborator, workload, consent, requirements, evaluator calibration, comparator workflow, or spend authorization.

The repository already contains the frozen comparative-pilot methodology and the Task-4 engineering path required to represent the evidence. A concrete pilot instance may be committed only after the real external facts below are independently supplied or approved and can be represented truthfully.

This file is **not** a concrete pilot instance and must not be cited as customer, pilot, external-validation, or commercial evidence. Its purpose is to make the remaining external gate exact and auditable.

## Already frozen from the verified protocol and Task-4 path

The following study semantics do not need to be renegotiated for the first Task-5 instance unless the protocol is versioned before execution:

- protocol ID: `comparative-external-pilot-v1`;
- evidence-contract version: `pilot-evidence-contract-v1`;
- manifest version: `pilot-evidence-manifest-v1`;
- primary study decision vocabulary: `APPROVE`, `REJECT`, `ABSTAIN`;
- Change Gate mapping: `SHIP -> APPROVE`, `NO_GO -> REJECT`, `REVIEW -> ABSTAIN`, `INCONCLUSIVE -> ABSTAIN`;
- required workflows: `FULL_INFERENCELEDGER`, `SEMANTICS_ABLATION`, `STRONG_CONVENTIONAL`;
- pairing key: `workload_item_id`;
- missing-outcome policy: `FAIL_CLOSED`;
- duplicate-identity policy: `FAIL_CLOSED`;
- exact monetary representation: canonical decimal strings;
- application rounding: none on the authoritative exact surface;
- exact aggregation: decimal exact sum;
- equality for authoritative exact amounts: exact decimal equality;
- legacy float monetary values: derived, non-authoritative analysis values;
- provider invocations: attempt-visible or explicitly unknown;
- ancillary billable calls: attempt-visible or explicitly unknown;
- health checks: non-inference only;
- evidence-acquisition semantics remain three independent axes: measurement, collection, assignment;
- unknown cost is not zero;
- failed/retried attempts are not automatically free;
- exact arithmetic does not establish provider-ledger or final-invoice truth;
- evidence-access parity is required for any workflow-superiority claim;
- historical outcomes remain immutable.

## External facts required to create the concrete instance

Every item in this section is execution-blocking. `TBD`, inferred, scraped, assumed, or internally invented values are not acceptable substitutes.

### 1. Real external decision owner

Required evidence:

- organization identifier or owner-approved pseudonym;
- accountable decision-owner role;
- confirmation that this person owns, approves, or is operationally accountable for the migration decision;
- explicit consent to use the selected workload under the declared retention/redaction policy;
- confirmation that requirements and practical margins were defined or approved before execution.

**Current state:** `MISSING_EXTERNAL_ATTESTATION`.

### 2. Externally owned workload

Required evidence:

- workload source;
- prospective selection procedure and inclusion/exclusion criteria;
- version identifier;
- item cardinality;
- immutable SHA-256 over the exact frozen bytes;
- stable per-item `workload_item_id`;
- critical segment tags and segment-selection rules;
- raw/redacted/transformed classification;
- retention class: `COMMITTED_SANITIZED` or `PRIVATE_RAW_HASH_REFERENCED` as approved by the owner;
- approved private raw location when private raw evidence is retained outside Git.

**Current state:** `MISSING_EXTERNAL_WORKLOAD`.

### 3. Exact migration under consideration

The owner must supply or approve:

- incumbent baseline model/provider/gateway/execution policy;
- candidate model/provider/gateway/execution policy;
- generation settings;
- retry and fallback behavior;
- the exact operational change the owner could actually approve or reject.

The preferred first case remains a cheaper-model migration with genuine retry/fallback behavior, but no model/provider identity is frozen here because that would precede the external decision context.

**Current state:** `MISSING_OWNER_APPROVED_CHANGE`.

### 4. Requirements and non-compensatory margins

Required before execution:

- absolute candidate-quality floor;
- permitted relative quality harm, if any;
- reliability/failure constraint;
- latency/SLO constraints and supported tail statistics;
- critical-segment hard constraints;
- economic requirement/accounting basis;
- practical decision margins for correct approvals, harmful/unsupported approvals, unnecessary rejection, abstention/coverage, effort, and delay.

Cost savings must not compensate for unacceptable quality, reliability, latency, or critical-segment behavior.

**Current state:** `MISSING_OWNER_APPROVED_REQUIREMENTS`.

### 5. Evaluator and calibration

A concrete instance must freeze:

- evaluator identity;
- evaluator version;
- what its score/pass means;
- evaluation population;
- known-good positive control with expected `PASS`;
- known-bad positive control with expected `FAIL`;
- calibration result `PASSED` before claim-bearing execution;
- missing-outcome policy;
- independent adjudication procedure;
- evaluator blinding where feasible.

The current runtime contract intentionally rejects a claim-bearing pilot evaluator whose calibration status is not `PASSED`.

**Current state:** `MISSING_EVALUATOR_AND_CALIBRATION`.

### 6. Strong conventional comparator

The external owner/team must identify the competent workflow that would otherwise be used for this decision. Freeze:

- workflow/tooling identity;
- inputs and evidence surfaces;
- calculations/uncertainty treatment;
- segment analysis;
- manual-review steps;
- release/decision criteria;
- abstention behavior;
- materially equivalent evidence-access mapping against InferenceLedger.

The comparator may be strong and may abstain. It must not use InferenceLedger's semantic-completeness validator or a hidden copy of the treatment under test.

**Current state:** `MISSING_EXTERNAL_COMPARATOR_WORKFLOW`.

### 7. Acquisition and assignment plan

Freeze for baseline and candidate:

- measurement: `OBSERVED` or `ESTIMATED`;
- collection: `CONTROLLED_REPLAY`, `SHADOW`, `LIVE`, or `OFFLINE_IMPORT`;
- assignment: `CONTROLLED` or `OBSERVATIONAL`;
- interleaving/randomization procedure and seed where applicable;
- treatment of missing executions and failed requests.

For the target migration-decision claim, baseline and candidate claim-bearing evidence should be observed. Any estimated arm remains semantically distinct and cannot masquerade as observed provider execution.

**Current state:** `REQUIRES_EXTERNAL_EXECUTION_DESIGN`.

### 8. Retry/fallback evidence plan

Freeze whether genuine retry/fallback behavior is expected to occur naturally or via a prospectively declared controlled reliability scenario.

At least one genuine retry, fallback, or failed billable/potentially billable attempt is required to support the retry/fallback-economics subclaim. If none occurs, that subclaim remains `INCONCLUSIVE` rather than being synthesized after the fact.

**Current state:** `REQUIRES_OWNER_APPROVED_PLAN`.

### 9. Economic accounting basis

The owner must approve which monetary surface answers the actual decision question, for example:

- execution-stack-reported request charge;
- provider/gateway ledger surface;
- exact reconstruction from observed usage plus frozen tariff;
- another explicitly named accounting basis.

The concrete instance must also freeze currency and any rate semantics. Provider ledger, gateway accounting, upstream billing, and final invoice remain distinct unless evidence joins them.

**Current state:** `MISSING_OWNER_ACCEPTED_ACCOUNTING_BASIS`.

### 10. Spend authorization

No paid provider execution is authorized by this file or by the instruction to prepare/freeze Task 5.

Before any paid call, record:

- authorization source;
- authorized currency;
- hard maximum spend ceiling;
- providers/accounts to which the authorization applies;
- whether the ceiling includes retries/fallbacks/ancillary billable attempts;
- stop behavior when the ceiling cannot be guaranteed.

Until a concrete amount is explicitly authorized, the effective ceiling is `$0` and paid execution is blocked.

**Current state:** `NOT_AUTHORIZED / EFFECTIVE_CEILING_0`.

## Concrete-instance commit rule

Do **not** create an executable `pilot_contract` by filling missing values with placeholders. The current pilot contract validates owner accountability/consent and evaluator calibration as claim-bearing prerequisites. A valid concrete instance must contain real values and pass the contract parser before execution.

When the external packet exists, create a new immutable experiment directory under `benchmarks/experiments/`, containing the completed pilot-instance specification and immutable workload/hash references. The concrete instance commit must be pushed and clean before the earliest included execution event.

A post-execution edit cannot retroactively establish preregistration. Any material change after execution starts creates a new instance revision and requires new execution for claim-bearing analysis.

## Ready-to-freeze gate

A concrete Task-5 pilot instance becomes `READY_TO_FREEZE` only when all of the following are evidenced:

1. real external decision owner and consent;
2. exact workload bytes or approved private hash-referenced bytes plus selection procedure;
3. owner-approved baseline, candidate, and exact migration;
4. owner-approved quality, reliability, latency, critical-segment, economic, and practical margins;
5. evaluator/version with passed known-good/known-bad calibration;
6. independent adjudication rule;
7. strong conventional comparator and evidence-access parity map;
8. acquisition/assignment/randomization plan;
9. retry/fallback observation plan;
10. retention/private-evidence location policy;
11. explicit paid-execution ceiling when paid calls are required.

Only after all eleven are satisfied should the concrete `pilot_contract` be committed. Only after that commit is pushed/clean and chronology is verified may execution become `READY_TO_EXECUTE`.

## Evidence classification at this commit

- Engineering evidence: Task-4 path remains `ENGINEERING_VERIFIED`.
- Task-5 pilot instance: `NOT_FROZEN / BLOCKED_EXTERNAL_FACTS_REQUIRED`.
- External decision-value evidence: `NOT_STARTED`.
- Customer validation: `NOT_STARTED`.
- Commercial validation: `NOT_STARTED`.
- Provider calls for this gate: `0`.
- Spend for this gate: `$0`.
- Historical outcomes changed: `NO`.
- Readiness increase from this gate: `NO`.

## Next admissible action

Obtain one real external collaborator packet covering the eleven ready-to-freeze items above. Then commit exactly one concrete pilot instance and run its parser/contract tests before any provider or customer-workload execution.