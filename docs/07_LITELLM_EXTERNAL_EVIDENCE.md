# LiteLLM External Evidence Boundary

**Research snapshot:** 2026-09-07  
**Integration scope:** LiteLLM `StandardLoggingPayload` → InferenceLedger execution evidence  
**Evidence class:** external execution-stack reported, not provider-invoice verified

## Why LiteLLM is the first external stack

InferenceLedger is not trying to replace an LLM gateway. LiteLLM already provides provider abstraction, routing, retries/fallbacks, spend tracking, and observability. The integration is intentionally complementary: LiteLLM executes traffic; InferenceLedger reconstructs and evaluates change evidence.

The first external integration therefore tests a commercially important product claim: InferenceLedger can consume evidence from an execution stack it does not own without pretending that stack-reported data is native pricing truth.

## Source contract inspected

The adapter targets LiteLLM `StandardLoggingPayload` as represented in the LiteLLM source tree inspected during this integration. Relevant fields include:

- `id`
- `trace_id`
- `litellm_call_id`
- `status`
- `custom_llm_provider`
- `model`
- `prompt_tokens`, `completion_tokens`, `total_tokens`
- `startTime`, `endTime`, `response_time`
- `response_cost`
- `response_cost_failure_debug_info`
- `cache_hit`
- `error_information`

Reference implementation inspected:

- https://github.com/BerriAI/litellm/blob/5f2b4d27d712847c0f4fef5333f24848983686f5/litellm/types/utils.py

At the inspected LiteLLM default-branch head, `StandardLoggingPayload.trace_id` is documented as the correlation id spanning multiple LLM calls that belong to one overall request, including retry/fallback flows. `litellm_call_id` remains separate call metadata and is not assumed to remain stable across every attempt. The adapter therefore groups on one shared `trace_id`, then rejects structurally ambiguous traces rather than interpreting every trace as a simple retry chain.

## Real local runtime pilot

**Pilot date:** 2026-09-10 UTC
**Evidence class:** FACT — real LiteLLM execution-stack telemetry; not provider-invoice evidence

LiteLLM `1.100.1` was installed only in an isolated environment outside the repository. Before capture, Ollama `0.34.0` was independently verified at `http://127.0.0.1:11434` with the installed `gemma3:270m` model (digest `e7d36fb2c3b3293cfe56d55889867a064b3a2b22e98335f2e6e8a387e081d6be`, GGUF, `268.10M`, `Q8_0`, Apple M2 / Metal). A real non-streaming LiteLLM completion used `model=ollama/gemma3:270m` and that endpoint. The response was not mocked, monkeypatched, fixture-backed, or manually constructed.

The native LiteLLM `standard_logging_object` was captured from a `CustomLogger` callback before transformation. The raw source remains outside version control at `/private/tmp/inferenceledger-litellm-pilot/raw/standard_logging_payload.json`; its SHA-256 is `b59f39ede3ffd9e93305d4643bc04ae53dd6d7bc555157c01e7283a46df38506`. The committed [sanitized source](../benchmarks/reports/litellm-local-gemma3-270m-20260910-sanitized-source.json) redacts only prompt and response content while preserving evidence-bearing identifiers, status, provider/model, timing, usage, cost, cache, and error fields. The [pilot report](../benchmarks/reports/litellm-local-gemma3-270m-20260910.md) contains the complete source-to-ledger audit.

The capture contained one successful record and one provider attempt:

- `id=chatcmpl-e45e1979-01cf-489f-87e3-1da8c47a8c66`
- `trace_id=509535a6-c09a-44f2-9a4c-1b6e0bf27437`
- `litellm_call_id=7994f489-19f1-4cab-b195-ea8e6ec5e04f`
- `custom_llm_provider=ollama`, `model=gemma3:270m`
- 24 prompt, 7 completion, 31 total tokens
- `response_time=0.5035700798034668` seconds
- `response_cost=0.0`, with no `response_cost_failure_debug_info`
- `cache_hit=null`

The existing importer reconstructed one succeeded `ProviderAttempt`, preserved the native `cache_hit=null` state, and recorded the zero amount as `REPORTED_BY_EXECUTION_STACK` with source `litellm_standard_logging_payload`. JSONL and SQLite round-trips both matched the imported trace, including provider usage and unknown cache state. The cost report remained zero and complete for this one observed attempt, but that amount is a local LiteLLM execution-stack report, not a provider invoice or cloud-pricing validation.

The real payload exposed one compatibility defect: the previous canonical cache field coerced LiteLLM `null` to `false`. The importer, JSONL model, SQLite schema migration, and regression tests now preserve unknown cache state as `null`. The separation of the LiteLLM model argument (`ollama/gemma3:270m`) into provider (`ollama`) and model (`gemma3:270m`) is intentional normalization. No route trace was executed, so reconciliation is correctly `MISSING_ROUTE` with no cost delta. No real retry/fallback chain arose; retry/fallback external validation remains **INSUFFICIENT EVIDENCE / INCONCLUSIVE**.

This pilot supports only the narrow claim that one real local LiteLLM runtime payload can be captured and reconstructed by InferenceLedger. It does not establish callback completeness, streaming behavior, retry/fallback behavior, provider invoice equivalence, cloud-provider reliability, production readiness, commercial validity, or general statistical validity.

## First baseline → candidate decision experiment

**Experiment date:** 2026-09-11 UTC  
**Evidence class:** FACT — local LiteLLM/Ollama execution-backed Change Gate decision; not provider-invoice or commercial evidence  
**Decision:** `INCONCLUSIVE`

The first migration loop used a versioned SYNTHETIC JSON-contract workload (`json-contract-synthetic-v1`, SHA-256 `04157fc5e5c084c25c7705c6f729b5697f3667ed2086d2291fdcb3762a039933`) and compared prompt-only JSON instructions against LiteLLM `response_format={"type":"json_object"}` on `ollama/gemma3:270m`. Pairing used `workload_item_id` with 32/32 coverage. Cost remained `REPORTED_BY_EXECUTION_STACK` local zeros. The non-compensatory Change Gate did not SHIP: zero-variance reported cost and attempt/retry deltas are statistically inconclusive, and 0/32 binary-harm upper bounds cross the 5% policy. Canonical artifacts live in [local-json-mode-20260911](../benchmarks/reports/local-json-mode-20260911/decision.md).

**FACT:** source telemetry `startTime`/`endTime` place execution at `2026-09-11T00:06:44.229721Z`–`2026-09-11T00:07:38.755322Z`, and the decision artifact was generated at `2026-09-11T00:08:08.732495Z`. A hand-written `captured_at_utc=2026-09-11T00:30:00Z` placeholder was withdrawn as `invalid`; it was not derived from StandardLoggingPayload timestamps.

**INSUFFICIENT EVIDENCE:** the experiment file declared `PRE_REGISTERED_BEFORE_EXECUTION`, but Git does not independently prove that. The specification and result artifacts first entered history together in commit `67825bb5e533fe9e301fc7a29b1ae741affbbc75` at `2026-09-11T00:12:06Z`, after execution. Future runs must commit a clean experiment specification before execution; `scripts/run_litellm_workload.py` now fail-closes on a dirty or untracked spec and records spec SHA-256, spec-commit SHA, source-commit SHA, workload SHA-256, and the telemetry-derived execution interval.

This experiment does **not** establish invoice correctness, production reliability, customer-workload validity, or commercial readiness.

## Monetary evidence semantics

`response_cost` is imported as:

`CostEvidenceKind.REPORTED_BY_EXECUTION_STACK`

It is **not** converted to `CALCULATED_FROM_USAGE` because InferenceLedger did not produce the underlying price quote.

Each known external amount stores:

- `reported_cost_usd`
- `cost_source = litellm_standard_logging_payload`
- `cost_source_record_id = <StandardLoggingPayload.id>`

Pricing-table provenance remains empty.

If `response_cost_failure_debug_info` is present, the attempt cost is `UNKNOWN` even when the payload also contains a numeric `response_cost`. This is a fail-closed rule.

A numeric zero is retained as a real reported zero when LiteLLM provides no cost-failure debug information. `unknown` and `$0` remain distinct.

## What `response_cost` does and does not mean

LiteLLM's cost model may include execution-stack pricing behavior beyond raw provider token tariffs. The inspected `CostBreakdown` contract includes input/output cost plus concepts such as cache cost, tool usage, guardrail cost, discounts, margins, and additional costs.

Therefore:

> A LiteLLM-reported cost is evidence of what the execution stack reported for that record. It is not automatically evidence of the provider invoice amount.

InferenceLedger preserves that distinction structurally rather than burying it in report prose.

## Known completeness limitations

A record importer cannot prove that every real provider invocation produced a callback record. This matters because LiteLLM has had current issues involving logging/cost visibility in specific paths, including streaming and model attribution.

Relevant issues reviewed during the integration include:

- https://github.com/BerriAI/litellm/issues/35124 — streaming path where a successful response may not yield the expected logging callback in the reported scenario.
- https://github.com/BerriAI/litellm/issues/34875 — raw callback `response_cost` may be absent in a streaming callback path; the reported workaround uses `standard_logging_object.response_cost` after cost computation.
- https://github.com/BerriAI/litellm/issues/35472 — spend-log model attribution can be incomplete/inconsistent in the reported scenario while standard logging data contains richer model information.
- https://github.com/BerriAI/litellm/issues/33572 — success/failure model identity can differ between backend-model and model-group representations in the reported scenario.

These issues are not generalized into a claim that LiteLLM logging is unreliable. They define the adapter's trust boundary: ingest the observed StandardLoggingPayload exactly, reject ambiguous identity, and never infer missing records or missing cost.

## Import invariants

The adapter currently requires:

1. at least one StandardLoggingPayload;
2. one shared non-empty `trace_id` for the imported execution evidence;
3. unique source record ids;
4. non-empty provider and model identity on every attempt;
5. valid success/failure status;
6. finite non-negative timing, token, and monetary values;
7. `total_tokens >= prompt_tokens + completion_tokens`;
8. chronological attempt indexing derived from observed timestamps, never inferred retry counters;
9. at most one terminal success, with no later records after that success.

If these invariants do not hold, the importer rejects the evidence rather than manufacturing a chain.

## Request-level semantics

- Provider/model: final observed attempt.
- Request latency: elapsed time from earliest attempt start to final observed attempt end.
- Request token fields: final observed attempt usage, matching the native response-level compatibility semantics.
- Full retry/fallback token and cost evidence: retained on the attempt chain.
- Request execution cost: sum of attempt costs only when every attempt has known cost evidence.
- Any unknown attempt cost: request total cost becomes unknown.

## Claims this integration can support

After engineering validation, this adapter can support claims such as:

- an observed LiteLLM call contained N provider attempts;
- the observed execution path changed provider/model;
- LiteLLM reported specific attempt-level costs with source record identity;
- the complete observed chain had a reconstructable external-reported total when every attempt was cost-known;
- retry/fallback amplification can be derived from the observed chain using the canonical known attempt cost, including external-reported cost.

## Claims this integration cannot support yet

It does **not** by itself establish:

- completeness of LiteLLM callbacks for all production traffic;
- provider invoice equivalence;
- causality of a model/provider change;
- statistically valid high-tail latency inference;
- production reliability;
- customer willingness to pay.

Those remain separate validation gates.

## Published-reference experiment

**Experiment date:** 2026-09-11 UTC  
**Evidence class:** FACT — local LiteLLM/Ollama execution-backed Change Gate on a frozen IFStruct v1.0 JSON-wrapper subset; not provider-invoice, customer, or official-leaderboard evidence  
**Decision:** `INCONCLUSIVE`  
**Pre-registration:** `GIT_PROVEN`

Mission 5 replaced the synthetic-workload limitation with IFStruct v1.0
(`Apache-2.0`, source commit `1948dda22fb08bb1fe15eeb5332119d6087889ac`). A
deterministic 100-item JSON + wrapper-object prefix
(`ifstruct-v1.0-json-wrapper-n100`, SHA-256
`35648eb88ea2b07008113e913b406186f5c9399cff3cf88bf853600fed2f7192`) was locked in
Git before any model call. Spec commit
`d14a2e19443c72f58f9d21dcbf7e2694d85f12dd` at `2026-09-11T01:21:41Z` precedes
source telemetry earliest `startTime` `2026-09-11T01:22:32.043512Z`.

Baseline was prompt-only unconstrained decoding; candidate added LiteLLM
`response_format={"type":"json_object"}` on the same `ollama/gemma3:270m`
prompts and generation settings. Pairing coverage was 100/100. Structure pass
rate was 0/100 on both arms. Local reported cost remained
`REPORTED_BY_EXECUTION_STACK` numeric zero. The non-compensatory Change Gate did
not SHIP: zero-variance cost deltas are statistically inconclusive. Canonical
artifacts live in
[ifstruct-json-mode-20260911](../benchmarks/reports/ifstruct-json-mode-20260911/decision.md).
Selection rationale is in
[08_IFSTRUCT_PUBLISHED_REFERENCE.md](./08_IFSTRUCT_PUBLISHED_REFERENCE.md).

This experiment does **not** establish invoice correctness, production
reliability, customer-workload validity, official IFStruct leaderboard
comparison, or commercial readiness.


