# InferenceLedger Documentation

InferenceLedger is a **bounded inference-change assurance** system. It asks whether a specific model, provider, or execution-policy change satisfies predeclared quality, reliability, latency, and economic requirements for a defined workload, and whether the evidence and remaining uncertainty can be reconstructed.

The existing gateway is reference infrastructure, not the product thesis. Current status lives in the repository [README](../README.md), [Canonical Project Map](./06_CANONICAL_PROJECT_MAP.md), and [Progress Tracker](./PROGRESS_TRACKER.md).

## Canonical documents

- [00 Strategy Brief](./00_STRATEGY_BRIEF.md): current product boundary, user, commercial trigger, evidence semantics, and engineering order.
- [05 Market and Product Decision — September 2026](./05_MARKET_AND_PRODUCT_DECISION_2026-09.md): current market challenge, competitor/substitute analysis, selected wedge, and ranked findings.
- [06 Canonical Project Map](./06_CANONICAL_PROJECT_MAP.md): repository identity, source ownership, legacy/reconciliation state, cleanup classification, and target dependency direction.

## Historical engineering documents

These documents preserve implementation detail from the former gateway-first thesis.
They are superseded and must not override the canonical product decision above:

- [01 Target Architecture](./01_TARGET_ARCHITECTURE.md): historical gateway/reference-executor architecture. Do not implement from it.
- [02 Implementation Roadmap](./02_IMPLEMENTATION_ROADMAP.md): historical gateway roadmap. Superseded by the current canonical documents.
- [03 Benchmark And Eval Plan](./03_BENCHMARK_AND_EVAL_PLAN.md): historical benchmark and evaluation mechanics. Superseded where it conflicts with the current evidence model.
- [04 Codex Quality System](./04_CODEX_QUALITY_SYSTEM.md): engineering workflow guidance.

## Evidence principle

- [08 IFStruct Published Reference](./08_IFSTRUCT_PUBLISHED_REFERENCE.md): executed local IFStruct JSON-wrapper Change Gate; recorded decision `INCONCLUSIVE`.
- [09 Absolute Quality Floor](./09_ABSOLUTE_QUALITY_FLOOR.md): Mission 5.1 decision-safety repair; future SHIP requires an explicit candidate-quality floor. Historical Mission 5 remains `INCONCLUSIVE`.
- [10 Provider Billing Validation Protocol](./10_PROVIDER_BILLING_VALIDATION_PROTOCOL.md): Mission 6A audit and 6B protocol lock. No provider calls and $0 spend. Provider billing-ledger and final-invoice validation remain `NOT_STARTED`.
- [11 OpenRouter Gateway Billing Validation](./11_OPENROUTER_GATEWAY_BILLING_VALIDATION.md): Mission 6B-OR pre-registration. OpenRouter request-level gateway billing reconciliation. Not direct OpenAI billing and not final-invoice validation.
- [12 OpenRouter Evidence Semantics](./12_OPENROUTER_EVIDENCE_SEMANTICS.md): Mission 6C post-hoc semantic audit. Historical 6B-OR remains `VALIDATED_MISMATCH`. Zero provider calls.
- [13 Decision Evidence Completeness Contract](./13_DECISION_EVIDENCE_COMPLETENESS.md): fail-closed representation contract for migration-decision bundles; distinguishes explicit unavailability from silent missing evidence.
- [14 Comparative External Pilot Protocol](./14_COMPARATIVE_EXTERNAL_PILOT_PROTOCOL.md): prospectively frozen methodology for the first comparative external decision-value pilot; concrete external owner/workload values remain execution-blocking until independently supplied and Git-locked.
- [15 Pilot Implementation Gap Matrix](./15_PILOT_IMPLEMENTATION_GAP_MATRIX.md): maps the frozen protocol to the minimum Task 3–4 engineering required before execution and explicitly defers non-pilot infrastructure.
- [16 Authoritative Pilot Decision Path](./16_AUTHORITATIVE_PILOT_DECISION_PATH.md): Task-3 selected execution/import → shared run persistence → paired decision/report path; legacy aggregate comparison remains non-authoritative for the pilot.
- [17 Pilot Evidence Contract](./17_PILOT_EVIDENCE_CONTRACT.md): Task-4 prospective exact-money, acquisition-semantics, retry/fallback visibility, manifest, evaluator, comparator-parity, study-output, and semantics-ablation contract on the authoritative path.
- [18 Task-5 External Pilot Acquisition and Qualification Package](./18_TASK5_EXTERNAL_PILOT_ACQUISITION.md): canonical collaborator-facing acquisition, eligibility, qualification, privacy, evidence-parity, and pre-freeze decision boundary for Task 5.
- [19 Task-5 Candidate Intake / Pre-Freeze Template](./19_TASK5_CANDIDATE_INTAKE_TEMPLATE.md): reusable fail-closed intake for collecting real external facts without fabricating a concrete pilot instance.
- [20 CI Dependency Reproducibility](./20_CI_DEPENDENCY_REPRODUCIBILITY.md): separates package compatibility intent from the exact Python 3.12/macOS ARM64 CI dependency set and documents lock verification/regeneration.

An unknown or potentially billable execution cost must never be silently represented as zero.
