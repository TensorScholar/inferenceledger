# Authoritative Pilot Decision Path

**Task:** 3 — make one pilot decision path authoritative.  
**Scope:** selected external execution/import path only.  
**Provider calls in this task:** none.  
**Spend in this task:** `$0`.  

## Purpose

Task 3 establishes one semantic owner from normalized execution/import evidence through the final migration-decision bundle. It does **not** refactor every benchmark or gateway path in the repository.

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
        |
        v
decide_stored_change()
        |
        +--> pairing audit
        +--> paired migration statistics
        +--> segment evidence
        +--> cost reconciliation
        +--> Change Gate
        +--> provenance / pre-registration classification
        |
        v
decision.json + decision.md + supporting decision artifacts
```

The execution adapter may change in a future concrete pilot, but any pilot adapter must cross the same normalized run-evidence boundary before comparison/report semantics are applied.

## Authoritative ownership

### Execution/import adapter

`inference_engine.application.services.benchmarking.litellm_arm_service`

Owns only the selected LiteLLM/external execution acquisition mechanics:

- frozen experiment/workload checks;
- LiteLLM completion invocation and callback capture;
- import of external logging evidence into `RequestTrace` / `ProviderAttempt`;
- deterministic workload-declared evaluation;
- raw/private evidence hashing and sanitized payload preservation;
- execution-provenance capture.

It does not own migration comparison or final decision semantics.

### Run-evidence boundary

`inference_engine.application.services.benchmarking.run_evidence_service.persist_benchmark_run`

Owns, for the selected path:

- exact request-context / trace coverage validation;
- aggregate run summarization;
- segment summarization;
- canonical run persistence;
- canonical workload-context persistence;
- optional deterministic report/segment artifact writes.

Adapters must not independently redefine these meanings after crossing this boundary.

### Migration decision boundary

`inference_engine.application.services.benchmarking.migration_decision_service.decide_stored_change`

Owns, for the selected path:

- workload-item pairing audit;
- provider/model migration comparison through `compare_paired_runs`;
- paired statistical evidence;
- segment evidence used by the gate;
- route/execution reconciliation;
- Change Gate evaluation;
- experiment chronology/pre-registration classification;
- final decision JSON/Markdown assembly.

Provider identity is allowed to differ between baseline and candidate. Workload identity, pairing, tags, context/trace coverage, and evidence sufficiency remain fail-closed.

## Thin adapters

The following scripts are adapters, not semantic owners:

- `scripts/run_litellm_workload.py` delegates selected external-arm execution to `execute_litellm_arm`.
- `scripts/decide_change.py` delegates the stored migration decision to `decide_stored_change`.

The scripts retain their existing command-line interface and compatibility helper exports where required by existing tests.

## Legacy aggregate comparison

`benchmarking.harness.compare_reports` and `scripts/run_benchmark.py compare` remain legacy aggregate diagnostics.

They are **not pilot-authoritative** and must not be used to support a migration approval/rejection claim. In particular, their historical same-provider comparability rule does not govern the selected pilot path.

Provider/model migrations on the authoritative path are evaluated through `compare_paired_runs`, whose comparability contract is based on frozen workload identity and explicit workload-item pairing rather than provider equality.

This Task-3 change intentionally avoids rewriting historical aggregate-report semantics merely to make every repository path identical.

## Cost-provenance reporting

The authoritative decision service derives the decision bundle's cost-evidence classification text from the actual stored attempt evidence:

- observed `CostEvidenceKind` values;
- observed external `cost_source` values.

The final decision path therefore does not hardcode a LiteLLM/local-specific provenance rule.

This is only a semantic-source correction. It does **not** establish exact generic monetary preservation, provider-ledger truth, or final-invoice truth.

## Historical compatibility

This Task does not regenerate, modify, or relabel Mission 4, Mission 5, Mission 6B-OR, or Mission 6C artifacts.

Historical report schemas remain readable. Existing low-level benchmarking functions remain available for historical readers and non-authoritative diagnostics.

## Task-4 boundary remains open

The authoritative orchestration path does **not** mean the pilot is ready to execute.

The following remain Task-4 requirements on this path:

- exact/reconstructable monetary persistence and equality semantics;
- explicit currency/rate/rounding contract;
- complete retry/fallback/ancillary-billable-attempt visibility or explicit unknowns;
- measurement vs estimated semantics;
- replay/shadow/live/import collection semantics;
- controlled vs observational assignment semantics;
- deterministic evidence-bundle integrity manifest;
- evaluator/population/positive-control record;
- pilot-specific pairing/missing-outcome policy integration;
- comparator evidence-parity record;
- decision-quality/abstention/effort/delay output contract;
- minimum semantics ablation required by the frozen pilot protocol.

No provider execution or paid call is required to establish Task 3.

## Supported claim after verification

After this change is CI-verified and merged, the supported engineering claim is:

> InferenceLedger has one selected pilot path with shared run-evidence persistence and one paired migration-decision/report owner, and its external LiteLLM execution script and decision script are thin adapters over those application services.

This does **not** support:

- external/customer decision-value validation;
- pilot readiness;
- provider billing or invoice truth;
- production readiness;
- comparative superiority;
- `PILOT_VALIDATED`;
- commercial validation.

## Broader issue #31

This closes the **pilot-critical Task-3 subset** of issue #31. It does not claim that every legacy script, CLI, API, gateway path, or generic benchmark workflow in the repository has been consolidated behind one universal orchestration service.

That broader cleanup remains deferred unless the concrete pilot or a later claim requires it.
