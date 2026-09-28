# AGENTS.md

## Project Direction

Historical gateway-era direction is withdrawn. InferenceLedger is evidence-driven inference-change assurance. The established repository name for that boundary is bounded inference-change assurance: whether a specific model, provider, or execution-policy change satisfies predeclared quality, reliability, latency, and economic requirements for a defined workload, and whether the evidence and remaining uncertainty can be reconstructed.

The current pilot path is Freeze → Capture → Ledger → Verify → Decide. See `docs/16_AUTHORITATIVE_PILOT_DECISION_PATH.md`. Routing and execution code that remains is reference infrastructure for collecting evidence, not the product boundary.

Task-5 preparation is STARTED. The pilot is NOT FROZEN. Execution is NOT STARTED. External validation is NOT ESTABLISHED. Calls are 0. Authorized spend is $0. External decision-value evidence, customer validation, and commercial validation remain `NOT_STARTED`. Do not treat engineering verification as external, customer, commercial, or production validation.

## Commercialization Direction

The first commercial wedge is LLM model/provider migration assurance. New product work should strengthen one change-centric workflow: ChangeRequest -> frozen DecisionContract -> evidence -> non-compensatory decision -> reconstructable bundle. Do not duplicate mature gateway, observability, or generic evaluation surfaces. Commercial validation remains NOT_STARTED until a real external team pays for a consequential decision workflow. See `docs/21_COMMERCIAL_PRODUCT_THESIS.md`.

## Non-Negotiable Engineering Rules

- Do not claim production readiness unless the code has real provider calls, strict CI, observable runtime behavior, and reproducible benchmark evidence.
- Do not add fake metrics, fake dashboards, echo responses, hardcoded savings, or placeholder integrations that present as complete.
- Prefer a narrow complete workflow over many incomplete platform components.
- Every optimization must have a baseline and a report with actual measured cost, latency, and quality impact.
- Keep the default stack small: FastAPI, provider SDKs, SQLite or DuckDB, pytest, ruff, mypy, and optional Redis only when the queue/cache path needs it.
- Avoid Kubernetes, TimescaleDB, service mesh, distributed schedulers, and multi-region abstractions until a local single-node benchmark proves the need.

## Done Means

- Relevant tests pass.
- Type and lint checks are strict, not ignored.
- Docs match implemented behavior.
- New public claims include evidence: command, fixture, workload, or benchmark report.
- Any new provider feature has timeout, retry, cancellation, error taxonomy, and cost accounting behavior.

## Review Expectations

- Review for correctness before style.
- Reject changes that improve appearances without measurable behavior.
- Look for hidden latency bottlenecks: blocking calls inside async code, unbounded concurrency, serialized batch paths, and unnecessary network calls.
- Look for hidden cost bugs: stale pricing, missing usage metadata, wrong token accounting, and retries that exceed budget.
- Look for quality regressions: cheaper model routing must be backed by eval results, not assumptions.

## Codex Workflow

- For difficult or ambiguous work, plan first and define acceptance criteria before coding.
- Use repo-scoped skills in `.agents/skills` for architecture and benchmark reviews.
- After implementation, run a self-review loop: tests, benchmark or smoke evidence, diff review, and documentation consistency check.

