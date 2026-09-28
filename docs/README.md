# InferenceLedger Documentation

## Current boundary

InferenceLedger is **evidence-driven inference-change assurance**. The established repository name for that boundary is bounded inference-change assurance: whether a specific model, provider, or execution-policy change satisfies predeclared quality, reliability, latency, and economic requirements for a defined workload, and whether the evidence and remaining uncertainty can be reconstructed.

It is not an inference gateway, router, optimization platform, benchmark framework, or billing system. Gateway-era material is retained below as historical context. It is not the current product boundary.

**Current pilot path:** Freeze → Capture → Ledger → Verify → Decide.

The authoritative engineering description of that path is [16 Authoritative Pilot Decision Path](./16_AUTHORITATIVE_PILOT_DECISION_PATH.md). Legacy aggregate benchmark execution is not the pilot path.

**Task-5 status**, restated from the repository [README](../README.md). This index does not change it:

| Surface | State |
| --- | --- |
| Preparation | STARTED |
| Pilot | NOT FROZEN |
| Execution | NOT STARTED |
| External validation | NOT ESTABLISHED |
| Calls | 0 |
| Spend | $0 |

External validation is not established. External decision-value evidence, customer validation, and commercial validation remain `NOT_STARTED`. That is not a production-readiness claim.

Current documents for this boundary:

- [README](../README.md)
- [06 Canonical Project Map](./06_CANONICAL_PROJECT_MAP.md)
- [16 Authoritative Pilot Decision Path](./16_AUTHORITATIVE_PILOT_DECISION_PATH.md)
- [Progress Tracker](./PROGRESS_TRACKER.md)
- [21 Commercial Product Thesis](./21_COMMERCIAL_PRODUCT_THESIS.md): frozen commercialization hypothesis, first wedge, ICP, differentiation boundary, non-goals, and validation target.\n- [22 Change Control Contract](./22_CHANGE_CONTROL_CONTRACT.md): versioned ChangeRequest/DecisionContract semantics and the dependency-safe bridge to the existing Change Gate.

## Historical context

These documents are preserved. They do not override the current boundary above.

- [00 Strategy Brief](./00_STRATEGY_BRIEF.md): September 2026 strategy context, including the earlier phrase “inference migration assurance.”
- [05 Market and Product Decision — September 2026](./05_MARKET_AND_PRODUCT_DECISION_2026-09.md): retained market decision. “Current repository contradiction” and “Ranked findings” are a historical audit, not the current product identity and not the current Task-5 blocker list.
- [01 Target Architecture](./01_TARGET_ARCHITECTURE.md): superseded gateway-era architecture. Do not implement from it.
- [02 Implementation Roadmap](./02_IMPLEMENTATION_ROADMAP.md): superseded gateway-era roadmap.
- [03 Benchmark And Eval Plan](./03_BENCHMARK_AND_EVAL_PLAN.md): superseded gateway-era benchmark plan.
- [04 Codex Quality System](./04_CODEX_QUALITY_SYSTEM.md): engineering workflow guidance. It is not a product-identity document.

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
