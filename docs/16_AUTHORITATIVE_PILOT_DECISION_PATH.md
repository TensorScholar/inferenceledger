# Authoritative Pilot Decision Path

**Task:** 3 — make one pilot decision path authoritative.  
**Scope:** selected external execution/import path only.  
**Task-3 status:** `COMPLETE / ENGINEERING_VERIFIED` in PR #42.  
**Task-4 follow-on:** `COMPLETE / ENGINEERING_VERIFIED` in PR #43 for this selected path.  
**Provider calls in Tasks 3–4 engineering work:** none.  
**Task-3/4 engineering spend:** `$0`.

## Purpose

Task 3 established one semantic owner from normalized execution/import evidence through the final migration-decision bundle. It did **not** refactor every benchmark or gateway path in the repository.

Task 4 subsequently hardened that selected path with the pilot-specific evidence contracts required by `comparative-external-pilot-v1`.

The selected pilot-authoritative path is:

```text
LiteLLM / external execution adapter
        |
        v
ProviderAttempt + RequestTrace + workload context
        |
        v
persist_benchmark_run()
        |
        +--> BenchmarkReport
        +--> segment evidence
        +--> SQLiteBenchmarkLedger
        +--> SQLiteBenchmarkContextStore
        +--> prospective pilot exact/acquisition sidecars
        |
        v
decide_stored_change()
        |
        +--> pairing audit
        +--> paired migration statistics
        +--> segment evidence
        +--> cost reconciliation
        +--> Change Gate
        +--> pilot semantic validation
        +--> provenance / pre-registration classification
        +--> deterministic evidence manifest
        |
        v
decision.json + decision.md + supporting decision artifacts
```

The execution adapter may change for a concrete pilot, but any claim-bearing adapter must cross the same normalized run-evidence boundary before comparison/report semantics are applied.

## Authoritative ownership

### Execution/import adapter

`inference_engine.application.services.benchmarking.litellm_arm_service`

Owns the selected LiteLLM/external acquisition mechanics:

- frozen experiment/workload checks;
- LiteLLM completion invocation and callback capture;
- complete quiescent payload-chain capture for retry/fallback evidence;
- import into `RequestTrace` / `ProviderAttempt`;
- exact pilot monetary extraction before legacy float analysis conversion;
- deterministic workload-declared evaluation;
- sanitized/raw-hash evidence output;
- delegation to the run-evidence service.

This does not make LiteLLM the product boundary. It is the current reference external adapter.

### Run-evidence boundary

`inference_engine.application.services.benchmarking.run_evidence_service.persist_benchmark_run`

Owns selected-path:

- trace/context coverage validation;
- run summarization;
- segment evidence;
- benchmark/context persistence;
- prospective pilot acquisition semantics and exact-cost sidecar persistence when supplied.

The selected script should not redefine these semantics.

### Migration decision boundary

`inference_engine.application.services.benchmarking.migration_decision_service.decide_stored_change`

Owns selected-path:

- stored baseline/candidate loading;
- pairing and pairing audit;
- workload-aware paired comparison;
- segment evidence;
- cost reconciliation;
- Change Gate;
- provenance/pre-registration representation;
- pilot semantic consumption and study decision;
- final decision bundle generation.

`workload_item_id`, not request UUID/order or provider equality, is the selected migration pairing identity.

## Thin adapters

### `scripts/run_litellm_workload.py`

Delegates the selected external-arm run to the application service.

### `scripts/decide_change.py`

Delegates the selected stored migration decision to the application service. The CLI may select the pilot semantic-enforcement mode, but the service owns the decision semantics.

## Legacy aggregate comparison

`benchmarking.harness.compare_reports` and `scripts/run_benchmark.py compare` remain legacy aggregate/reference diagnostics.

They are **not pilot-authoritative** and must not be used to support the Task-5 comparative migration approval/rejection claim.

Their historical same-provider comparability rule therefore does not govern the selected paired pilot path.

This is the key reason issue #31 is `PARTIALLY_IMPLEMENTED`, not closed: the first-pilot contradiction is bounded, while generic/reference orchestration still has parallel ownership.

## Cost-provenance reporting

The selected migration decision path derives cost evidence from stored attempt/source metadata and, for a prospective pilot, the Task-4 exact monetary evidence.

A legacy generic reporting helper still contains historical LiteLLM-oriented wording for non-pilot paths. It does not govern the prospective pilot's exact/evidence-contract section.

Task 3 therefore removed the contradiction from the selected path rather than claiming a full repository report rewrite.

## Task-4 pilot evidence hardening — complete on selected path

The section that was originally titled **“Task-4 boundary remains open”** described the state at Task-3 completion. PR #43 subsequently closed those **pilot-specific** gaps.

Implemented for the selected prospective pilot path:

- exact decimal-string attempt/request monetary evidence;
- explicit currency/rate/rounding/aggregation/equality policy;
- exact-cost sidecar persistence and exact-to-derived-float boundary;
- complete retry/fallback payload-chain preservation or explicit unknown cost;
- non-inference OpenAI-compatible health checking with SDK retries disabled;
- separate measurement, collection, and assignment semantics;
- frozen owner/workload/evaluator/pairing/comparator/study-output contract schema;
- semantics ablation using the same evidence and Change Gate;
- deterministic `pilot-evidence-manifest-v1`;
- fail-closed workload hash/cardinality rebinding at decision time;
- human-readable pilot evidence semantics in `decision.md`.

These are prospective pilot contracts. They do **not** establish:

- repository-wide replacement of legacy float/SQLite `REAL` monetary fields;
- a generic non-pilot manifest contract;
- generic execution-evidence semantics across every legacy surface;
- provider ledger or final invoice truth;
- production readiness.

Those distinctions preserve issues #37–#39 as broader generic scopes.

## Historical compatibility

Tasks 3–4 do not regenerate, modify, or relabel Mission 4, Mission 5, Mission 6B-OR, or Mission 6C artifacts.

Historical readers remain supported.

Mission 6B-OR remains `VALIDATED_MISMATCH`.

## Current Task-5 boundary

The pilot-critical engineering path is ready to represent a valid concrete instance, but no real instance is frozen.

Task-5 execution remains:

`BLOCKED — EXTERNAL FACTS REQUIRED`

A real instance must still supply/approve:

- accountable external owner and consent;
- frozen workload and selection procedure;
- baseline/candidate change;
- critical segments and hard requirements;
- evaluator identity/version with passed controls;
- strong conventional comparator and evidence parity;
- acquisition/assignment and retry/fallback plan;
- accounting basis;
- paid-spend ceiling if paid execution is required.

PR #44 was a draft preparation gate. Its useful preparation semantics are intended to be superseded by the Task-5 acquisition and intake documents, which are prepared but not yet committed to the repository; it is **CLOSED / UNMERGED / SUPERSEDED** and remains historical preparation context only. Its closure is not an executed pilot or validation result.

## Supported claim

After Tasks 3–4, the supported engineering claim is:

> One selected prospective comparative-pilot path has authoritative execution/import-to-decision ownership and can preserve the pilot-specific evidence semantics required by the frozen protocol.

Unsupported claims include:

- comparative decision-value superiority;
- customer validation;
- provider billing truth outside the stated accounting surface;
- final-invoice truth;
- production readiness;
- commercial validation.

## Broader issue #31

Issue #31 remains open for generic/reference orchestration debt.

The first-pilot path does not require a whole-repository orchestration rewrite before external instance acquisition. Any further #31 work must be justified by a concrete claim or external pilot need rather than architectural neatness alone.
