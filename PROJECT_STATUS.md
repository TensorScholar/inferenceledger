# Project Status

Status date: 2026-09-28

## Current state

InferenceLedger is in the **external decision-value validation phase**, not a broad feature-build phase.

Strategic thesis:

> **NARROWED — bounded inference-change assurance**

Current research question:

> Does explicit inference-specific evidence semantics improve consequential migration decisions versus a strong conventional workflow at acceptable decision coverage, effort, abstention, and delay?

The latest `main` HEAD before commercialization work is `156723973661feb4b437f2cd5cf83b15a144c95d`, a documentation-only Task-5 acquisition follow-up. CI run #242 on that exact SHA was cancelled after waiting for the self-hosted runner and therefore is not CI verification. The latest code-bearing engineering-verified anchor remains `3ca56334d5136c58853554e9cbcf078761ba7160`, the merge commit for PR #43; CI #210 passed on that exact SHA.

## Tasks 1–4

Pilot-critical engineering for the first comparative external pilot path is **COMPLETE / ENGINEERING_VERIFIED**.

| Task | PR | Verified meaning | Scope boundary |
| --- | --- | --- | --- |
| 1 | #28 | `decision-evidence-completeness-v1` fail-closed representation contract | completeness is not evidence strength or external validation |
| 2 | #41 | `comparative-external-pilot-v1` prospectively freezes the comparative methodology | protocol does not create a collaborator, workload, or validation result |
| 3 | #42 | one selected execution/import → stored evidence → paired decision/report path is authoritative | generic repository-wide orchestration remains broader than this path |
| 4 | #43 | pilot-specific exact monetary surface, acquisition semantics, attempt visibility, evaluator/comparator/output contracts, integrity manifest, and non-inference health checks | legacy/generic repository surfaces are not all migrated to these pilot contracts |

This does **not** mean all engineering or architectural debt is complete.

## Task 5

Current phase: **Task 5 — Comparative External Decision-Value Pilot**.

- Task-5 preparation: **STARTED**
- concrete pilot instance: **NOT FROZEN**
- execution readiness: **BLOCKED — EXTERNAL FACTS REQUIRED**
- pilot execution: **NOT STARTED**
- provider/customer calls for Task 5: **0**
- authorized Task-5 paid spend: **$0**
- external decision-value evidence: **NOT_STARTED**
- customer validation: **NOT_STARTED**
- commercial validation: **NOT_STARTED**

PR #44 was a fail-closed pilot-instance preparation draft. Its useful preparation semantics are superseded by `docs/18_TASK5_EXTERNAL_PILOT_ACQUISITION.md` and `docs/19_TASK5_CANDIDATE_INTAKE_TEMPLATE.md`; it is **CLOSED / UNMERGED / SUPERSEDED** and remains historical preparation context only. This disposition is not evidence of an executed pilot, a customer, external decision value, or increased readiness.

The primary Task-5 blocker is not a missing pilot-critical subsystem. It is the absence of a real external instance with independently supplied owner/workload/requirements/evaluator/comparator and consent facts.

The canonical Task-5 acquisition/qualification package and candidate intake are `docs/18_TASK5_EXTERNAL_PILOT_ACQUISITION.md` and `docs/19_TASK5_CANDIDATE_INTAKE_TEMPLATE.md`. They organize external-fact collection and qualification only; they do not freeze a concrete pilot, authorize spend, execute a pilot, or increase the validation state.

## Current engineering truth

Implemented and verified on the selected pilot-authoritative path:

- durable provider-attempt chains and fail-closed unknown-cost semantics;
- provider/pricing provenance;
- workload-paired statistics and critical-segment evidence;
- non-compensatory Change Gate behavior;
- decision-evidence completeness;
- one authoritative pilot decision path;
- prospective exact decimal-string monetary evidence;
- separate measurement / collection / assignment semantics;
- deterministic pilot evidence manifest;
- evaluator/population/pairing/comparator-parity/study-output contracts;
- non-inference OpenAI-compatible health checks.

Still unresolved at generic repository scope:

- broad benchmark/reference-executor orchestration consolidation (#31);
- branch protection/ruleset and runner trust governance (#33);
- gateway-era module ownership audit (#35);
- post-change revalidation/drift contract (#36);
- generic non-pilot decision-bundle manifest scope (#37);
- generic execution-evidence semantics beyond the pilot contract (#38);
- repository-wide exact-money migration away from legacy float/SQLite `REAL` paths (#39).

These are not current blockers to **freezing** a real Task-5 instance unless the selected external case specifically depends on one of them.

## Historical evidence boundary

Historical outcomes are immutable.

- Mission 4: `INCONCLUSIVE`.
- Mission 5: `INCONCLUSIVE`.
- Mission 6B-OR: `VALIDATED_MISMATCH` and externally executed on its isolated OpenRouter slice.
- Mission 6C: post-hoc semantic clarification only; no historical relabel.

Mission 6B-OR is not direct OpenAI billing-ledger truth, final-invoice truth, production economics, customer validation, or comparative decision-value validation.

## Distribution and CLI identity

The installable distribution is `inferenceledger`. The canonical console command is `inferenceledger smoke`. The internal import package remains `inference_engine`, and the top-level `inference_engine/__init__.py` shim remains the tested fresh-checkout compatibility owner. The legacy `inference-smoke` command is retained through `0.1.x` as a compatibility alias, with earliest removal in `0.2.0` only after supported-consumer evidence permits it.

This identity normalization does not change pilot evidence, external validation, or product readiness.

## CI and governance

Current CI uses `runs-on: [self-hosted, macOS, ARM64]`, with job name `lint-type-test`, Python 3.12, an isolated `.venv`, Ruff, mypy, and pytest.

The workflow keeps `contents: read` and checkout `persist-credentials: false`.

Current GitHub metadata still reports `main` as **unprotected**. A live ruleset read for this private repository currently returns a GitHub plan/capability 403, so ruleset enforcement must not be claimed until the account/repository capability changes. Therefore issue #33 remains open regardless of successful CI runs.

Repository CI/dev dependency resolution is frozen for the Python 3.12/macOS ARM64 CI lane by `requirements/ci-py312-macos-arm64.txt`. CI pins `pip==25.0.1`, verifies a dependency-intent digest before installation, installs the project editable under the constraints, runs `pip check`, and verifies the exact installed graph. `pyproject.toml` remains the compatibility/intention surface and provider/local-serving extras remain optional. Issue #32 is **CLOSED / COMPLETED** after exact-head and post-merge acceptance verification.

## Status semantics

- `ENGINEERING_VERIFIED` is not `EXTERNALLY_VALIDATED`.
- `EXTERNALLY_EXECUTED` is not `PILOT_VALIDATED`.
- `PILOT_VALIDATED` is not `COMMERCIALLY_VALIDATED`.
- None of the above is a production guarantee.

Current readiness percentages have been retired from active status because the repository has no measurement methodology that makes such percentages decision-grade. Older percentages remain historical planning estimates in Git history only.

## Canonical source of truth

Use the following precedence for current interpretation:

1. live GitHub/code/tests and merged PR state;
2. immutable experiment artifacts for historical experiment facts;
3. frozen protocol/contracts;
4. `docs/PROGRESS_TRACKER.md` for current project-management state;
5. older planning/status documents only when explicitly historical.

The next strategic objective is one real comparative external pilot instance, not a broad feature sprint.
