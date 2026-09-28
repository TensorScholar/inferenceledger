# Change Control Contract

Status date: 2026-09-28  
Contract status: **v1 foundation / engineering verification pending CI**

This document defines the first change-centric product contract introduced for the commercialization track. It does not replace the existing pilot evidence contract or historical experiment formats.

## Purpose

The commercial product needs one top-level object that represents the engineering decision being made, rather than exposing benchmark runs as the product abstraction.

The v1 flow is:

```text
ChangeRequest
    |
    v
DecisionContract
    |
    v
existing evidence acquisition / comparison path
    |
    v
ChangeGatePolicy
    |
    v
APPROVE / REJECT / ABSTAIN product outcome
```

The existing Change Gate remains the decision engine. This contract does not fork or silently redefine its statistical semantics.

## ChangeRequest v1

Implementation:

- `src/inference_engine/domain/change_control/models.py`

Version:

- `change-request-v1`

A `ChangeRequest` owns:

- stable change identity;
- change type;
- human-readable title and reason;
- baseline system reference;
- candidate system reference;
- workload reference;
- declared evidence-source identifiers;
- explicit lifecycle state;
- the SHA-256 of the frozen decision contract once requirements are frozen.

Baseline and candidate references carry provider/model identity and may carry a SHA-256 over the exact external configuration representation. The workload reference may carry the immutable workload SHA-256 and item count.

The domain does not assume that provider/model strings alone uniquely identify an execution configuration.

## Lifecycle

The supported lifecycle is explicit:

```text
DRAFT
  -> REQUIREMENTS_FROZEN
  -> EVIDENCE_COLLECTING
  -> READY_FOR_DECISION
       -> APPROVED -> DEPLOYED -> INVALIDATED
       -> REJECTED
       -> ABSTAINED
```

Invalid transitions raise rather than being silently accepted.

`APPROVE`, `REJECT`, and `ABSTAIN` are distinct product outcomes. The current benchmarking engine still exposes its established internal gate vocabulary; product-surface mapping is a later application concern.

## DecisionContract v1

Version:

- `decision-contract-v1`

A contract cannot be frozen until all of the following are present:

- exact baseline configuration SHA-256;
- exact candidate configuration SHA-256;
- exact workload SHA-256;
- accountable `frozen_by` identity;
- timezone-aware `frozen_at` timestamp;
- explicit requirements.

The contract binds the requirements to the exact baseline, candidate, workload, and change ID. Its deterministic `content_sha256()` is recorded by `ChangeRequest` when requirements are frozen.

The digest is an integrity fingerprint. It is not a digital signature and does not by itself prove that the supplied inputs are true or representative.

## Requirements

The v1 requirement surface intentionally mirrors only decision semantics that the current Change Gate can enforce:

- maximum mean cost delta;
- maximum failure harm rate;
- maximum mean successful-latency delta;
- maximum accepted-outcome harm rate;
- absolute minimum candidate accepted-outcome rate;
- evidence pair-coverage minima;
- confidence/bootstrap constraints;
- optional attempt/retry operational constraints;
- critical-segment tail guards;
- tail-inference requirement.

The absolute candidate quality floor is mandatory in the commercial contract. There is no silent 0% quality-floor default.

## Revision rule

Requirements may be revised only while the change is still `REQUIREMENTS_FROZEN` and before evidence collection begins.

A revision:

- must reference the exact previous contract hash;
- increments the revision by exactly one;
- may change requirements;
- may not change baseline identity/configuration, candidate identity/configuration, or workload identity/hash.

Once evidence collection starts, changing the requirements through this contract is rejected. A materially different change requires a new prospective decision context rather than retroactive threshold editing.

## Change Gate adapter

Implementation:

- `src/inference_engine/application/services/change_control/policy_adapter.py`

The adapter maps a `DecisionContract` to the existing `ChangeGatePolicy`.

Dependency direction is deliberate:

```text
domain.change_control
        ^
        |
application change-control adapter
        |
        v
benchmarking.change_gate
```

The domain contract does not import benchmarking implementation types.

## Scope boundary

This foundation does **not** yet provide:

- a new CLI surface;
- web UI;
- persistence for ChangeRequest/DecisionContract;
- GitHub Checks;
- provider execution;
- a new evaluation framework;
- a new decision algorithm;
- commercial validation;
- production-readiness evidence.

Those surfaces must build on this contract rather than introduce parallel decision semantics.
