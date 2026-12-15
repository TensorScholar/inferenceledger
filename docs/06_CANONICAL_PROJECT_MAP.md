# Canonical Project Map

Status date: 2026-09-19

This map defines the current repository ownership boundary after Tasks 1–4. It supersedes the 2026-09-03 architecture snapshot as a **current-state map** while preserving that earlier audit in Git history.

Latest code-bearing main anchor before this docs-only reconciliation: `3ca56334d5136c58853554e9cbcf078761ba7160`.

## Canonical identity

| Surface | Current state | Target / policy | Status |
| --- | --- | --- | --- |
| Repository | `TensorScholar/inferenceledger` | same | canonical |
| Product name | `InferenceLedger` in active strategy/status docs | same | canonical |
| Python distribution | `inferenceledger` | canonical distribution-facing identity | canonical |
| Python source package | `src/inference_engine` | retained; import-package rename is not required for product identity | active |
| Top-level import shim | `inference_engine/__init__.py` | retained/tested fresh-checkout compatibility owner | active |
| CLI | `inferenceledger smoke` canonical; `inference-smoke` compatibility alias | alias retained through 0.1.x; earliest removal 0.2.0 after supported-consumer evidence | canonical + compatibility |
| API | FastAPI reference executor | reference/integration surface, not product thesis | retain narrowly |
| Pilot decision artifacts | versioned decision/evidence bundle | selected authoritative path | active |
| Release identity | no generalized production-readiness claim | no release claim without evidence | guarded |

Historical experiment artifact names are not renamed for identity cleanup. Distribution identity and Python import-package identity are intentionally decoupled: the public package/CLI may be InferenceLedger while stable internal imports remain `inference_engine`.

## Product boundary

InferenceLedger is a **bounded inference-change assurance** system.

It is not primarily a generic inference gateway, generic router, generic evaluation platform, dashboard product, universal billing platform, or provider leaderboard.

Routing, batching, caching, provider execution, and API surfaces may remain as reference infrastructure where they support reproducible migration evidence. They are not the product center.

The current research question is whether explicit inference-specific evidence semantics improve consequential migration decisions versus a strong conventional workflow at acceptable coverage, effort, abstention, and delay.

## Current source map

### Domain and evidence semantics

- `src/inference_engine/domain/models/` — request/response, provider-attempt, execution/economic evidence models;
- `src/inference_engine/domain/cost/` — legacy/reference pricing and cost calculation;
- `src/inference_engine/benchmarking/` — workload/eval/pairing/statistics/Change Gate, pilot contracts, exact pilot evidence, bundle manifest, reporting;
- `src/inference_engine/infrastructure/telemetry/` — request/route trace persistence contracts;
- `src/inference_engine/infrastructure/importers/` — external evidence adapters including LiteLLM;
- `src/inference_engine/infrastructure/models/` — reference provider backends.

### Application-level pilot owners

The selected first-pilot path has explicit application owners:

- `application.services.benchmarking.litellm_arm_service` — selected external/LiteLLM acquisition adapter;
- `application.services.benchmarking.run_evidence_service.persist_benchmark_run()` — run report, segment, context, and persistence owner;
- `application.services.benchmarking.migration_decision_service.decide_stored_change()` — stored paired migration decision/report owner.

The selected path is documented in [`16_AUTHORITATIVE_PILOT_DECISION_PATH.md`](./16_AUTHORITATIVE_PILOT_DECISION_PATH.md).

### Thin pilot adapters

- `scripts/run_litellm_workload.py` delegates selected external-arm execution to the application service;
- `scripts/decide_change.py` delegates the selected migration decision to the application service.

### Legacy/reference surfaces

`scripts/run_benchmark.py` and `benchmarking.harness.compare_reports()` remain legacy aggregate/reference surfaces. They are **not pilot-authoritative**.

The generic benchmark script still owns substantial reference-executor orchestration, and the legacy aggregate comparator still carries same-provider comparability behavior. That is why issue #31 remains partially implemented rather than closed.

## Evidence ownership

### Durable attempts and unknown cost

Provider attempts are now durable evidence records. Failed/retried invocations are not categorically zero-cost: unknown cost remains unknown, and known amounts require explicit evidence.

This historical 2026-09-03 P0 finding is therefore **implemented for the current evidence model**; it is not a current Task-5 blocker.

### Pricing/economic semantics

Provider/pricing provenance and fail-closed cost evidence exist.

For the prospective pilot path, Task 4 adds an **exact decimal-string authoritative monetary surface** with explicit currency, rate/equality/aggregation semantics and exact attempt-chain totals.

Generic benchmark/reference paths still retain binary `float` and SQLite `REAL` monetary fields. Therefore issue #39 remains partially implemented; Task 4 did not perform a repository-wide monetary migration.

### Workload pairing and segments

Workload identity, paired comparison, segment evidence, critical-segment Change Gate checks, and missing-outcome fail-closed behavior are implemented for the selected decision path.

### Acquisition semantics

The prospective pilot contract represents three independent axes:

- measurement: observed vs estimated;
- collection: controlled replay / shadow / live / offline import;
- assignment: controlled vs observational.

These are pilot-specific contracts today. Generic execution-evidence semantics across every legacy surface remain broader issue #38 scope.

### Integrity manifest

`pilot-evidence-manifest-v1` is deterministic, versioned, distinguishes committed sanitized bytes from private hash references, and has offline fail-closed verification.

That satisfies the first-pilot bundle requirement. It does not automatically close issue #37's generic non-pilot bundle scope.

### Health checks

The OpenAI-compatible reference backend health check uses model metadata retrieval, not Chat Completions, with SDK automatic retries disabled. TGI uses its health endpoint and local vLLM health checking does not issue inference.

The selected/reference health-check path therefore no longer creates an untracked inference probe. Issue #40 can be evaluated for acceptance/closure independently from broader Task 5.

## Historical architecture findings

The 2026-09-03 project map identified the following as unresolved at that time:

- request-centric rather than attempt-centric evidence;
- zero-cost failed-trace semantics;
- insufficient provider/pricing provenance;
- same-provider-only aggregate comparison;
- missing segment/evidence-mode contracts;
- overgrown benchmark orchestration.

Those were valid findings at that historical anchor. They are not silently rewritten.

Current disposition:

| Historical finding | Current disposition |
| --- | --- |
| durable attempt evidence / unknown cost | implemented before Tasks 1–4; preserved |
| provider/pricing provenance | implemented for supported evidence paths |
| same-provider contradiction | bypassed on the pilot-authoritative paired path; legacy aggregate path remains |
| segment evidence | implemented |
| decision-evidence completeness | Task 1 / PR #28 |
| authoritative pilot path | Task 3 / PR #42 |
| pilot acquisition semantics | Task 4 / PR #43 |
| pilot exact money | Task 4 / PR #43; generic legacy floats remain |
| pilot integrity manifest | Task 4 / PR #43; generic issue remains broader |
| non-inference health check | Task 4 / PR #43 |
| generic orchestration consolidation | still open beyond pilot path |

## Canonical dependency direction

The desired dependency direction remains:

```text
core/domain evidence semantics
        |
        v
application use cases
  execute / import / persist / compare / decide
        |
        v
ports / normalized evidence boundaries
        |
        v
adapters
  reference executor
  external telemetry/execution adapters
  SQLite/JSON persistence
  CLI/scripts/API
```

Rules:

- provider SDK types do not define economic domain semantics;
- FastAPI does not own migration-decision logic;
- SQLite schema is persistence, not the product contract;
- pilot scripts delegate decision semantics to application services;
- quality remains narrow/importable evidence, not a generalized eval platform;
- routing remains an execution input, not the product thesis.

## Current backlog classification

### Pilot-critical path — complete / engineering-verified

- decision-evidence completeness (#28);
- comparative pilot protocol (#41);
- selected authoritative decision path (#42);
- pilot exact monetary evidence;
- retry/fallback exact attempt-chain visibility or explicit unknowns;
- pilot acquisition semantics;
- pilot integrity manifest;
- evaluator/pairing/comparator/study-output contracts;
- non-inference OpenAI-compatible health checks (#43).

### Generic/governance work — still separate

- issue #31 — generic/reference orchestration consolidation;
- issue #33 — main protection and runner trust boundary;
- issue #35 — gateway-era reachability/ownership audit;
- issue #36 — post-change revalidation/drift evidence;
- issue #37 — generic non-pilot integrity manifest;
- issue #38 — generic evidence-acquisition semantics;
- issue #39 — generic exact monetary representation/migration.

### Do not build by default

- learned/smart routing;
- broad provider catalog expansion;
- dashboard polish;
- graph database / generic provenance query language;
- universal invoice platform;
- generalized evaluation framework.

Each future engineering item must answer:

> What specific claim or next experiment does this work enable or protect?

## GitHub governance state

Current workflow:

- `name: CI`;
- job display name: `lint-type-test`;
- runner labels: `[self-hosted, macOS, ARM64]`;
- Python 3.12;
- isolated `.venv`;
- Ruff, mypy, pytest;
- workflow permission: `contents: read`;
- checkout `persist-credentials: false`.

Current live metadata still reports `main` as **unprotected**. Issue #33 therefore remains open.

CI success is engineering verification, not external validation.

## Reproducibility boundary

Repository verification separates dependency intent from the tested resolution. `pyproject.toml` remains authoritative for package compatibility ranges; `requirements/ci-py312-macos-arm64.txt` is the exact runtime/dev constraint set for the Python 3.12 macOS ARM64 CI lane. CI pins `pip==25.0.1`, rejects dependency-intent drift before installation, preserves editable `.[dev]` installation under constraints, runs `pip check`, and rejects any missing/unexpected/version-mismatched installed distribution. Provider/local-serving extras remain outside ordinary CI. See `docs/20_CI_DEPENDENCY_REPRODUCIBILITY.md`.

## Task-5 boundary

A real Task-5 instance is blocked by external facts, not by another generic infrastructure sprint.

PR #44 was a draft preparation gate. Its useful preparation semantics are superseded by docs 18/19; it is **CLOSED / UNMERGED / SUPERSEDED** and remains historical preparation context only. This does not create an executed pilot.

Before execution, the frozen protocol still requires a real external owner/workload, consent, baseline/candidate, predeclared requirements, calibrated evaluator, strong comparator, evidence parity, acquisition/assignment semantics, retry/fallback plan, and explicit spend authorization if paid execution is needed.

The Task-5 acquisition/qualification package and candidate intake template are prepared as `docs/18_TASK5_EXTERNAL_PILOT_ACQUISITION.md` and `docs/19_TASK5_CANDIDATE_INTAKE_TEMPLATE.md` but are not yet committed to the repository; preparation artifacts do not supply external facts, freeze a pilot instance, authorize spend, execute a pilot, or establish validation evidence.

Historical outcomes, including Mission 6B-OR `VALIDATED_MISMATCH`, remain immutable.
