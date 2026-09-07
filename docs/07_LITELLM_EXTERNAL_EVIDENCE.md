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
