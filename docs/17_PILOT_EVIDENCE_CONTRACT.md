# Pilot Evidence Contract

**Task:** 4 — close pilot-critical evidence gaps on the authoritative path.  
**Protocol:** `comparative-external-pilot-v1`.  
**Contract:** `pilot-evidence-contract-v1`.  
**Manifest:** `pilot-evidence-manifest-v1`.  
**Scope:** prospective comparative pilot only.  

## Purpose

Task 4 does not create customer evidence. It makes the Task-3 authoritative path capable of
representing the evidence required by the frozen comparative-pilot protocol without silently
collapsing incompatible meanings.

A real pilot remains blocked until an external decision owner supplies/approves the concrete
workload, requirements, evaluator, critical segments, accounting basis, comparator workflow, and
consent before execution.

## Exact monetary evidence

Prospective pilot economic evidence uses a separate exact surface:

- currency is explicit;
- known amounts are canonical decimal strings;
- attempt-level amounts are preserved before float-based statistical analysis;
- exact aggregation uses decimal addition with no application rounding;
- calculated costs require exact rate strings plus pricing provenance and exact usage-rate
  reconstruction;
- execution-stack-reported charges preserve their source and source-record identity;
- unknown attempt cost has no numeric value and requires an explicit reason;
- a request with any unknown attempt cost has no exact numeric total.

The existing `float` / SQLite `REAL` fields remain readable for historical compatibility. For a
prospective pilot they are **derived, non-authoritative analysis values** only. Paired statistical
code may consume float conversions derived from the exact surface; the stored decimal strings
remain the economic source of record.

Exact arithmetic proves arithmetic correspondence to the recorded semantic surface. It does not
prove that the surface is a provider ledger, upstream bill, or final invoice.

## Attempt-chain visibility

The selected LiteLLM adapter now accepts the complete quiescent StandardLoggingPayload chain for
one logical workload request. Multiple payloads are treated as retry/fallback attempts rather than
an error condition.

For pilot runs:

- the canonical `RequestTrace` attempt count must match the exact-cost attempt count;
- provider attempt chains must be preserved when provider invocations occurred;
- each economically relevant attempt is either assigned exact known monetary evidence or an
  explicit unknown reason;
- no unknown attempt is coerced to zero.

The adapter itself does not issue an additional inference probe outside the workload call.

## Health checks

OpenAI-compatible health checking no longer issues a Chat Completions request. It uses model
metadata retrieval with SDK retries disabled (`max_retries=0`). Endpoints that cannot satisfy this
non-inference capability check fail the health check rather than falling back to an untracked
completion.

This removes the known path where a potentially billable inference probe could disappear from the
economic ledger. It does not prove that every third-party provider treats every metadata endpoint as
free; the claim is narrower: the reference health check no longer invokes inference.

## Acquisition semantics

Pilot run evidence records three independent axes:

1. **measurement** — `OBSERVED` or `ESTIMATED`;
2. **collection** — `CONTROLLED_REPLAY`, `SHADOW`, `LIVE`, or `OFFLINE_IMPORT`;
3. **assignment** — `CONTROLLED` or `OBSERVATIONAL`.

These fields are persisted separately from workload identity and from one another. The selected
comparative decision claim requires observed baseline and candidate evidence. An `ESTIMATED` arm
cannot be represented as measured provider attempts, measured latency/failure outcomes, or reported
billable totals.

## Frozen pilot-instance contract

A pilot experiment using `comparative-external-pilot-v1` must include a complete `pilot_contract`.
The contract fails closed unless it contains, before execution:

- external organization identifier or approved pseudonym;
- accountable decision-owner role;
- confirmation that the owner owns/approves the decision;
- consent confirmation;
- confirmation that requirements were approved before execution;
- workload source, selection procedure, version, item count, SHA-256, retention mode, and critical
  segments;
- baseline/candidate acquisition semantics;
- accounting basis, currency, exact representation/rate/rounding/aggregation/equality semantics;
- evaluator identity/version/population/measures;
- both known-good and known-bad evaluator positive controls with calibration status `PASSED`;
- explicit missing-outcome and independent-adjudication rules;
- workload-item pairing key with fail-closed duplicate/missing policy;
- strong comparator workflow plus materially equivalent evidence-access surfaces;
- decision-quality, abstention, coverage, effort, and delay endpoint definitions;
- the three required workflows: full InferenceLedger, semantics ablation, and strong conventional
  comparator;
- artifact retention and manifest policy.

Task 4 intentionally does not populate these fields with invented external facts.

## Claim-boundary enforcement and semantics ablation

The internal Change Gate remains the engineering decision primitive. Pilot study vocabulary is
separate:

- `SHIP` → `APPROVE`;
- `NO_GO` → `REJECT`;
- `REVIEW` → `ABSTAIN`;
- `INCONCLUSIVE` → `ABSTAIN`.

Under `FULL_INFERENCELEDGER`, a semantic contract violation overrides the study-level result to
`ABSTAIN` even if the internal Change Gate would otherwise approve.

Under `SEMANTICS_ABLATION`, the exact same stored evidence, pairing, statistics, thresholds, and
Change Gate are used, but this semantic-validity override is bypassed. This isolates the incremental
value of the evidence-semantics layer rather than changing data access or decision thresholds.

The strong conventional comparator remains a separately executed workflow. Its evidence-access
parity must be recorded; it may not be deliberately weakened into a strawman.

## Study endpoints

The comparative study records these outcomes separately rather than collapsing them into a single
score:

- harmful approvals;
- unsupported approvals;
- correct approvals;
- unnecessary rejections;
- abstentions;
- decision coverage;
- integration effort;
- evidence-collection effort;
- review effort;
- decision delay;
- manual semantic reconciliations;
- missing/incomparable evidence surfaces found.

Abstaining on every case therefore produces low decision coverage rather than appearing to be a
successful assurance strategy.

## Deterministic evidence manifest

The pilot bundle uses `pilot-evidence-manifest-v1`.

Each entry contains:

- logical relative path;
- artifact role;
- retention class;
- SHA-256 when bytes exist or are referenced;
- byte size when bytes exist or are referenced;
- required flag;
- verification semantics;
- an explicit unavailable reason when applicable.

Entries are sorted deterministically. The manifest contains no generated timestamp.

`COMMITTED_SANITIZED` entries are verified offline against local bytes. `PRIVATE_RAW_HASH_REFERENCED`
entries preserve only a logical reference, hash, and byte size in the bundle; manifest verification
checks the reference structure, not the truth of inaccessible private bytes. Required artifacts
that are explicitly unavailable cause verification failure.

The manifest does not sign artifacts and does not prove that evidence is true, complete,
representative, or correctly interpreted. It proves correspondence to the bytes or hash references
that the bundle declares.

Use:

```bash
python scripts/audit_evidence_manifest.py \
  --manifest /path/to/bundle/evidence-manifest.json \
  --bundle-root /path/to/bundle
```

The audit is offline and performs no provider/network calls.

## Historical compatibility

Task 4 does not regenerate or relabel Mission 4, Mission 5, Mission 6B-OR, or Mission 6C. Historical
float schemas and stored reports remain readable. The pilot-only exact/acquisition tables are
prospective sidecars.

## Supported engineering claim after verification

After exact-head CI, merge, and post-merge CI, the supported claim is:

> The selected InferenceLedger pilot path can preserve exact decimal-string attempt-chain monetary
> evidence, distinguish acquisition semantics, fail closed on pilot semantic violations at the
> study-decision boundary, produce a deterministic integrity manifest, and expose the preregistered
> comparator/ablation/study-output contracts without rewriting historical evidence.

This still does **not** establish:

- customer decision value;
- superiority over a strong conventional workflow;
- production economics;
- provider-ledger or final-invoice truth;
- `PILOT_VALIDATED`;
- commercial validation.
