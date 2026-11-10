# M7-B Pre-Registration — SPEC (v2)

Status: DRAFT v2 for owner commit + push BEFORE any paid call. Written by the read-only stage-1b
investigator; not committed by the preparer. `prereg/SPEC.md` (v1) and `prereg/CRITERIA.md` (v1)
remain unchanged; v2 supersedes them and is the binding version if pushed.

Evidence base (all local, no paid call): stage-1a `workbench/m7a/raw/500-509`, stage-1b
`workbench/m7a/raw/510-527`. Grades: E1 = raw output, E2 = code/artifact fact with path:line,
E3 = inference. Unknown = NOT-VERIFIED. No hedging words are used.

## 1. Product question

For OpenRouter models that LiteLLM 1.100.1 does not price, does the number LiteLLM reports (and a
naive consumer's sum of it) differ from the dedicated-key usage delta, and does the project's
reconciliation rule add decision value over that number?

## 2. Arms (N=50 each, one fresh dedicated OpenRouter key per arm, per-key limit <= USD 0.05)

| # | Arm | Model | LiteLLM route / path | LiteLLM 1.100.1 map status | est. USD/arm (x3) |
|---|---|---|---|---|---|
| 1 | UNMAPPED-LITELLM-openrouter-route | `openai/gpt-4o-mini-2024-07-18` | `litellm.completion(model="openrouter/openai/gpt-4o-mini-2024-07-18")` | key `openrouter/openai/gpt-4o-mini-2024-07-18` ABSENT (E1 raw/523) | 0.00211500 |
| 2 | MAPPED-CONTROL | `openai/gpt-oss-120b` | `litellm.completion(model="openrouter/openai/gpt-oss-120b")` | key PRESENT (E1 raw/523; control PASS raw/523) | 0.00025275 |
| 3 | DIRECT-REFERENCE | `openai/gpt-4o-mini-2024-07-18` | repo direct OpenRouter path (`openrouter_billing_run.issue_chat_completion`), no LiteLLM | n/a | 0.00211500 |
| 4 | UNMAPPED-LITELLM-openai-compatible-route | `openai/gpt-oss-safeguard-20b` | `litellm.completion(model="openai/gpt-oss-safeguard-20b", api_base="https://openrouter.ai/api/v1", extra_body={"usage": {"include": True}})` | key `openai/gpt-oss-safeguard-20b` ABSENT; plain key ABSENT; `openrouter/` key ABSENT (E1 raw/526) | 0.00105750 |

Arm 3 uses the model and path allowed by S4c: `validate_experiment_spec` ACCEPTS the frozen 6B-OR
spec unchanged (E1 raw/524) and the runner sends `model=REQUESTED_MODEL`
(`openrouter_billing_run.py:216`, constant at `openrouter_billing.py:28`). Arm 3 therefore needs NO
code change and NO spec change (E1 raw/524).
Arms 1 and 4 are the unmapped arms; the two unmapped models differ because arm 3 is bound to the
frozen model, which IS mapped in LiteLLM's plain `openai/` key space (`gpt-4o-mini-2024-07-18`
present, E1 raw/526) and therefore cannot be the unmapped arm-4 model.
Arm 4 is included because S2e e1/e2 shows a recorded 0.0 with `response_cost_failure_debug_info`
while the response carries `usage.cost` (E1 raw/520, raw/526) — the condition stated for arm 4.

Rejected alternatives (recorded, not used): `mistralai/mistral-nemo` and `openai/gpt-oss-120b` as
arm-3 models are REJECTED by `validate_experiment_spec` with
`OpenRouterBillingError: requested model must be the frozen OpenRouter snapshot` (E1 raw/524).
A spec-only model edit would not be enough for any other model: the runner hard-codes
`REQUESTED_MODEL` and the frozen guard compares the response model to it
(`openrouter_billing_run.py:216/683/761/846`), and `provider_only`/`provider_order` are frozen to
`["openai"]` (`openrouter_billing_run.py:171-174`, `openrouter_billing.py:712`).

## 3. Hypotheses

- H1 (the baseline's number is wrong): for an arm, B_naive (section 4) differs from that arm's
  dedicated-key usage delta by more than `max(1e-9 USD, 1% of the delta)`, OR B_naive is None/0
  while the delta > 0.
- H2 (the project adds decision value): for an arm, `openrouter_billing.reconcile_sum_vs_key_delta`
  (exact Decimal equality, frozen policy epsilon=null) followed by `classify_experiment` returns
  MISMATCH or INCONCLUSIVE for the arm's B_naive, while B_naive is a usable billing number
  (numeric, non-null, and within the H1 tolerance of the key delta). "Usable" is defined only by
  numeric value, null-ness and agreement with the key delta; the `response_cost_failure_debug_info`
  flag is NOT part of this definition.

## 4. Baselines

- B_naive = sum over the 50 responses of the LiteLLM standard-logging payload `response_cost`
  (exact decimal strings; no float equality).
- B_strong = B_naive + (i) a check of `response_cost_failure_debug_info` (a payload carrying that
  field is UNKNOWN, never 0, for the purposes of B_strong) + (ii) a comparison of B_naive with the
  dedicated-key usage delta under the H1 tolerance.

## 5. Design

Workload: frozen 6B-OR file `benchmarks/workloads/openrouter-billing-economics-n50.jsonl`
(sha256 2b986ccfd0f23cb0c8d6ea2f87a38358d55760ffe79a81b5fa541c08ab90f24f, 50 items, E1 raw/527);
max_tokens 8, temperature 0, stream false, no fallbacks, no retries, no BYOK, one fresh key per arm.
Environment: LiteLLM exactly 1.100.1, `LITELLM_LOCAL_MODEL_COST_MAP=true` (map source = local,
E1 raw/514/520/523), openai SDK 2.20.0 for the arm-4 route (E1 raw/520).
Measurements per arm: LiteLLM payload `response_cost` per response, `response_cost_failure_debug_info`
presence, dedicated-key usage before/after (stable x2 poll), and for arm 3 the provider
`usage.cost`, generation `total_cost` and key delta.

## 6. Stops and budget (recomputed, x3 margin, 90 prompt + 1 completion tokens, N=50)

| Arm | in $/token | out $/token | est. USD/arm |
|---|---|---|---|
| 1 UNMAPPED-LITELLM-openrouter-route | 1.5e-07 | 6e-07 | 0.00211500 |
| 2 MAPPED-CONTROL | 1.8e-08 | 6.5e-08 | 0.00025275 |
| 3 DIRECT-REFERENCE | 1.5e-07 | 6e-07 | 0.00211500 |
| 4 UNMAPPED-LITELLM-openai-compatible-route | 7.5e-08 | 3e-07 | 0.00105750 |

Total 4-arm budget: 0.00554025 USD. Largest arm: 0.00211500 USD, below the 0.05 USD/arm stop
threshold. Prices from the saved OpenRouter model list (E1 raw/523). Unmapped OpenAI-family models
whose estimate exceeds 0.05 USD are TOO EXPENSIVE and excluded (12 of 41 unmapped candidates, E1
raw/523). Credit top-up: USD 5.

Stops: abort an arm if its projected cost exceeds 0.05 USD, if provider error rate exceeds 10%
(5/50), or on any protocol violation (wrong model, fallback, BYOK, retry, wrong route).

## 7. Prediction (recorded before execution, rewritten from S2f/S2e evidence)

Arm 1 — UNMAPPED-LITELLM-openrouter-route, `openai/gpt-4o-mini-2024-07-18`:

1. LiteLLM's OpenRouter chat route always adds `usage={"include": True}` to the request body
   (`litellm/llms/openrouter/chat/transformation.py:170-171`; the only other body/params writers in
   that file are the base transformer at :165 and the extra_body merge at :166) — E2, raw/514.
2. OpenRouter returned `usage.cost` for this model on the repo's direct path, which sends NO
   usage-accounting parameter (`openrouter_billing.py:721-728`): the committed 6B-OR decision shows
   R2 MATCH, R3 MATCH, R4 MATCH and R5 MATCH, and R4 MATCH requires
   `sum(response usage.cost) == dedicated-key usage delta` by exact Decimal equality — E1, raw/527.
3. When the response carries `usage.cost`, LiteLLM stores it in the response hidden params
   (`transformation.py:212-226`) and `response_cost_calculator` returns that provider cost before
   any map lookup (`cost_calculator.py:1768-1782` read at :1848-1850) — E2, raw/514.
4. Runtime confirmation in the pinned venv: OpenRouter route, unmapped model, response carrying
   `usage.cost` 1.395e-05 -> payload `response_cost` 1.395e-05, no failure-debug; mapped control
   gives exactly tokens x mapped rate — E1, raw/520 (section S2e.5).

Therefore, for arm 1: B_naive = sum of provider-reported costs, and by point 2 that sum equals the
dedicated-key delta (within the H1 tolerance), and R4 on that number returns MATCH.
PREDICTED OUTCOME ARM 1: H1 does NOT hold and H2 does NOT hold -> FALSIFIED for arm 1.
Pre-registered branch: if OpenRouter omits `usage.cost` for this model in this run (provider
behavior for a new run is NOT-VERIFIED), LiteLLM records 0.0 with
`response_cost_failure_debug_info` (E1 raw/505 case b, raw/520 e1/e2) while the delta > 0, so H1
holds and arm 1 is SUPPORTED. Both branches are fixed before execution.

Arm 4 — UNMAPPED-LITELLM-openai-compatible-route, `openai/gpt-oss-safeguard-20b`:

1. The writers of the hidden provider-cost key are the OpenRouter chat/image/image-edit
   transformations and the streaming handler; the OpenAI-compatible route does not write it
   (E2, raw/514, writer list).
2. Sending `extra_body={"usage": {"include": True}}` on that route puts `usage` in the outgoing body
   (E1, raw/525, raw/526), so the response is expected to carry `usage.cost`; provider behavior for
   this model id is NOT-VERIFIED.
3. Runtime confirmation: OpenAI-compatible route, unmapped model, response carrying `usage.cost`
   1.395e-05 -> payload `response_cost` 0.0 with `response_cost_failure_debug_info` present
   (E1, raw/526). For a mapped model on the same route, LiteLLM ignores the provider cost and
   records tokens x mapped rate instead (E1, raw/520 e3 and raw/525).

Therefore, for arm 4: B_naive = 0.0 while the dedicated-key delta > 0, so H1 holds (the baseline
number is wrong) and H2 does NOT hold (B_naive is not a usable billing number, so the project rule
is not separating a usable baseline from an unusable one).
PREDICTED OUTCOME ARM 4: SUPPORTED on H1, H2 not held.

Arms 2 and 3 are controls: arm 2 must satisfy |B_naive - delta| <= tolerance (else the harness is
at fault and all arms are INCONCLUSIVE); arm 3 provides the independent provider-cost reference for
arm 1's model.

Experiment-level prediction: the PROBLEM exists (at least one arm shows a wrong baseline number:
arm 4 predicted SUPPORTED), while on the OpenRouter route the LiteLLM baseline is serviceable for
the unmapped model (arm 1 predicted FALSIFIED).

EXPLICIT SCOPE SENTENCE: this experiment tests whether the PROBLEM exists; it does NOT by itself
test the project's uniqueness over B_strong, because B_strong already detects a None/0 baseline
number through the failure-debug check and the key-delta comparison. A uniqueness-over-B_strong
claim requires a separate comparison that is NOT part of this pre-registration.

## 8. Witness plan (before the first paid call)

1. Create a NEW branch from `origin/main` containing ONLY the preregistration files
   (`SPEC-v2.md`, `CRITERIA-v2.md`). The earlier witness came from a pull_request CI run, so the
   witness for this experiment must also be a pull_request CI run.
2. Push the branch, then open a DRAFT pull request. The DRAFT PR triggers the CI run.
3. CI triggers (`.github/workflows/ci.yml:3-7`): `pull_request:` (any pull request, no branch
   filter) and `push:` with `branches: [main]` only. A push to the new branch alone does NOT start
   CI; the pull_request event does. The job runs on a self-hosted macOS ARM64 runner
   (`ci.yml:19`) with a 10-minute timeout (`ci.yml:20`).
4. Record the pushed commit SHA, the GitHub server-side timestamp, and the CI run URL in the run
   log. No paid call before all three are recorded.
5. After the witness, corrections are new dated notes, never silent edits of these files.

## 9. Owner checklist (before the first paid call)

1. Four dedicated OpenRouter inference keys (one per arm), fresh usage = 0, per-key limit
   <= USD 0.05, no BYOK; key values are never printed or committed.
2. Credit top-up USD 5 (worst-case authorized spend 0.00554025 USD with x3 margin).
3. Witness per section 8 (branch + DRAFT PR + CI run + SHA + timestamp).
4. Map checks under the pinned venv: `openrouter/openai/gpt-4o-mini-2024-07-18` ABSENT,
   `openrouter/openai/gpt-oss-120b` PRESENT, `openai/gpt-oss-safeguard-20b` ABSENT — record output.
5. Workload sha256 must equal 2b986ccfd0f23cb0c8d6ea2f87a38358d55760ffe79a81b5fa541c08ab90f24f.
6. Run order: MAPPED-CONTROL (harness sanity) -> UNMAPPED-LITELLM-openrouter-route ->
   UNMAPPED-LITELLM-openai-compatible-route -> DIRECT-REFERENCE; settle key usage after each arm;
   apply the section 6 stops.

## 10. NOT-VERIFIED

- Whether OpenRouter returns `usage.cost` for `openai/gpt-oss-safeguard-20b` in the paid run.
- Whether the live (remote) LiteLLM cost map matches the pinned local map.
- Provider behavior in a new run for any model id (the committed 6B-OR run is the evidence for
  `openai/gpt-4o-mini-2024-07-18` only).
- The GitHub server-side timestamp and CI run of the witness (owner action).
- Every paid-call result; zero spend was made in stage 1a and stage 1b.

## 11. Amendment v2.1 (written before the witness push)

- Arm 4 is split. 4a = OpenAI-compatible route WITHOUT extra_body (typical configuration); 4b = WITH extra_body={"usage":{"include":true}} (sensitivity). Both N=50, one fresh key each, model openai/gpt-oss-safeguard-20b. Added budget 0.0010575 USD; new total 0.00659775 USD.
- Prediction for 4a and 4b: B_naive = 0.0 with a failure-debug flag (H1 holds) if the model is absent from every LiteLLM key space; 4b additionally tests "gateway cost supplied but ignored".
- Recorded limitation: the LiteLLM proxy spend logs are not exercised; static read (raw/514) says the proxy reuses the SDK payload value.
- Recorded limitation: gpt-oss-safeguard-20b is a reasoning/safety model; with max_tokens 8 the visible completion may be empty; cost accounting is unaffected.
