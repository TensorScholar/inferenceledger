# Migration Decision `local-json-mode-20260911`

**Final decision:** `INCONCLUSIVE`

This artifact reconstructs one baseline → candidate Change Gate decision from paired
workload items, imported executions, and attempt-level cost evidence.

## Identity

- Generated at (UTC): `2026-09-11T00:08:08.732495+00:00`
- Classification: `SYNTHETIC`
- Workload: `benchmarks/workloads/json-contract-synthetic-v1.jsonl`
- Workload SHA-256: `04157fc5e5c084c25c7705c6f729b5697f3667ed2086d2291fdcb3762a039933`
- Workload items: `32`

## Runtime

- captured_at_utc: `2026-09-11T00:30:00+00:00`
- litellm_version: `1.100.1`
- ollama_version: `0.34.0`
- model_argument: `ollama/gemma3:270m`
- model_digest_prefix: `e7d36fb2c3b3293c`
- endpoint: `http://127.0.0.1:11434`
- host_arch: `arm64`
- runtime_note: `Apple M2 / Metal local Ollama. LiteLLM installed only in an isolated environment outside the repository.`

## Baseline

- Run id: `local-json-mode-20260911-baseline`
- Definition: LiteLLM non-streaming completion to ollama/gemma3:270m with temperature=0.0, max_tokens=128, and no response_format. JSON shape is requested only in the prompt.
- Rationale: This is the current prompt-only structured-output practice for the JSON-contract workload.

## Candidate

- Run id: `local-json-mode-20260911-candidate`
- Definition: Same model, endpoint, temperature, max_tokens, and prompts as baseline, plus LiteLLM response_format={"type":"json_object"} so the execution stack requests JSON mode.
- Rationale: Enabling execution-stack JSON mode is a real inference-policy change teams actually consider for JSON-contract tasks. The workload is held constant.

## Execution counts

- Baseline requests: 32
- Candidate requests: 32
- Baseline successes/failures: 32/0
- Candidate successes/failures: 32/0
- Baseline attempts/retries: 32/0
- Candidate attempts/retries: 32/0

## Pairing audit

- Pairing key: `workload_item_id`
- Baseline count: 32
- Candidate count: 32
- Matched pairs: 32
- Coverage: 1.0
- Unmatched baseline ids: `()`
- Unmatched candidate ids: `()`
- Duplicate ids present: `()`
- Ambiguous: `False`

## Quality

- Evaluator: `json_field_equals exact JSON field equality; not semantic quality`
- Baseline pass rate: 0.0 (0/32)
- Candidate pass rate: 0.25 (8/32)

## Latency

- Baseline p50/p95: 378 / 734 ms
- Candidate p50/p95: 449 / 1249 ms
- Note: Observed nearest-rank percentiles only. This report does not emit inferential p95/p99 confidence intervals.

## Cost evidence

- Baseline: `{'attempt_cost_kinds': {'reported_by_execution_stack': 32}, 'cost_sources': {'litellm_standard_logging_payload': 32}, 'unknown_attempt_count': 0, 'request_cost_evidence_complete': True, 'reported_total_usd': 0.0}`
- Candidate: `{'attempt_cost_kinds': {'reported_by_execution_stack': 32}, 'cost_sources': {'litellm_standard_logging_payload': 32}, 'unknown_attempt_count': 0, 'request_cost_evidence_complete': True, 'reported_total_usd': 0.0}`
- Rule: LiteLLM response_cost remains REPORTED_BY_EXECUTION_STACK. Local numeric zero is not provider-invoice evidence.

## Change Gate

- Decision: `INCONCLUSIVE`
- Pass/fail/review/inconclusive: 2/0/4/6


## Limitations

- Intervals are candidate-minus-baseline central mean-difference uncertainty estimates under empirical workload-item resampling; they are not production guarantees.
- Successful-latency evidence is conditioned on workload items that succeeded in both runs; failure-rate evidence must be interpreted alongside it.
- Accepted-outcome evidence is emitted only where request-level acceptance is determinable in both runs; incomplete quality evidence reduces pair coverage.
- Failure-rate and accepted-outcome intervals use paired BCa risk-difference approximation and require at least 10 discordant pairs; they are not exact McNemar-compatible intervals.
- Samples with zero empirical paired-difference variance retain the observed effect but suppress confidence intervals rather than claiming degenerate certainty.
- High-tail latency inference, including p95/p99 confidence intervals, is intentionally not produced by this central paired bootstrap primitive.
- Configured sample and discordant-pair floors are conservative product policies, not universal statistical power guarantees.
- This is an intersection benchmark gate: favorable checks never offset failed or inconclusive required checks.
- SHIP means the configured replayable benchmark gate passed; it is not a production reliability or causal-effect guarantee.
- Observed p95/p99 checks are descriptive hard guards unless a future tail-inference method is explicitly supplied.

## Unsupported claims

- production proven
- invoice validated
- commercially validated
- customer-workload validated
- p95/p99 inferential latency claims
- SHIP is not production readiness
- local reported zero cost is not invoice validation
- synthetic workload is not a customer workload
