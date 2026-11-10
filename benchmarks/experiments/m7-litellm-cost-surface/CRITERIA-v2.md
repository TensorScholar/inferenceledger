# M7-B Pre-Registration — CRITERIA (v2)

Status: DRAFT v2 for owner commit + push BEFORE any paid call (same push as SPEC-v2.md).
Written before execution; after the witness push, corrections must be new dated notes, never
silent edits. `prereg/CRITERIA.md` (v1) is unchanged; v2 supersedes it.

Grades for every recorded claim: E1 = raw output in this workdir, E2 = code/artifact fact with
path:line at the recorded SHA, E3 = inference (never a conclusion alone). Unknown =
NOT-VERIFIED. No hedging language in results. The single prediction lives in SPEC-v2 section 7.

## (a) B_naive and B_strong

- B_naive = sum over the 50 responses of the LiteLLM standard-logging payload `response_cost`
  (exact decimal strings; no binary-float equality).
- B_strong = B_naive + (i) a check of `response_cost_failure_debug_info`: a payload carrying that
  field makes B_strong UNKNOWN rather than 0, and (ii) a comparison of B_naive with the
  dedicated-key usage delta under the tolerance in (b).

## (b) H1 predicate — the baseline's number is wrong

For each arm: tolerance = max(1e-9 USD, 1% of key_delta), key_delta = key usage after minus
before, taken from the arm's own fresh key after settlement.
H1 holds iff EITHER: (1) B_naive is numeric and |B_naive - key_delta| > tolerance; OR
(2) B_naive is None or 0 while key_delta > 0.
H1 is evaluated on B_naive only. The `response_cost_failure_debug_info` flag is not used in the H1
predicate; it is reported alongside it and is used by B_strong only.
Control: arm 2 (MAPPED-CONTROL) must satisfy |B_naive - key_delta| <= tolerance; if it does not,
the harness is at fault and every arm is INCONCLUSIVE. Free/zero-priced ids are INVALID
candidates (stage-1a raw/507).

## (c) H2 predicate — the project adds decision value

Same data as H1, applied to B_naive. Run `openrouter_billing.reconcile_sum_vs_key_delta`
(exact Decimal equality; frozen 6B-OR policy epsilon=null) with the arm's B_naive as amount_sum,
then `classify_experiment`.
H2 holds iff the rule status for that arm is MISMATCH or INCONCLUSIVE AND B_naive is a usable
billing number, where "usable" means: numeric, non-null, and |B_naive - key_delta| <= tolerance.
"Usable" is defined ONLY by numeric value, null-ness and agreement with the key delta. The
`response_cost_failure_debug_info` flag is NOT part of this definition; a flag-carrying payload
with B_naive = 0 therefore fails the "usable" test on the value grounds alone.
R4/R5 note (stage-1a E1/E2): R4 uses amount_sum = sum of response usage.cost
(`openrouter_billing_run.py:962`, sum_c at :531/:514); R5 uses sum of generation total_cost
(:969, sum_d at :532/:515-517). They are DISTINCT rules sharing one helper
(`openrouter_billing.py:863`); identical reason strings when statuses coincide are a reporting
property, not a duplicate rule.

## (d) Outcome mapping

Per arm:

| Arm | H1 | H2 | Outcome | Condition |
|---|---|---|---|---|
| 1 UNMAPPED-LITELLM-openrouter-route | not held | not held | FALSIFIED | B_naive numeric and within tolerance of key_delta; rule returns MATCH |
| 1 | held | any | SUPPORTED | B_naive None/0 or beyond tolerance while key_delta > 0 |
| 1 | any | held | SUPPORTED | rule flags while B_naive is usable |
| 2 MAPPED-CONTROL | any | any | INCONCLUSIVE | control outside tolerance = harness fault |
| 3 DIRECT-REFERENCE | n/a | n/a | reference | provider usage.cost, generation total_cost, key delta recorded |
| 4 UNMAPPED-LITELLM-openai-compatible-route | held | not held | SUPPORTED | B_naive = 0 while key_delta > 0, and the rule's INCONCLUSIVE on that number adds no separation because B_naive was never usable |

Experiment level: SUPPORTED if at least one arm holds H1; FALSIFIED if no arm holds H1 and the
control passed; INCONCLUSIVE if the key did not settle, provider error rate > 10%, a protocol
violation occurred, or the control arm failed.
EXPLICIT SCOPE SENTENCE: this experiment tests whether the PROBLEM exists; it does NOT by itself
test the project's uniqueness over B_strong. B_strong detects a None/0 baseline number through the
failure-debug check and the key-delta comparison, so a uniqueness-over-B_strong claim needs a
separate comparison that is NOT part of this pre-registration.

## (e) Numeric validity

- All money compared through Decimal (never binary-float equality); tolerance comparisons in
  Decimal; exact decimal strings reported, with a rounded display value shown alongside.
- A LiteLLM payload with `response_cost_failure_debug_info` is UNKNOWN for the repo importer
  (stage-1a raw/505 section S2.5: complete=False), never 0; B_naive still records the numeric
  payload value and the flag is reported next to it.
- Numeric payload `response_cost` without that field is REPORTED_BY_EXECUTION_STACK, canonical
  decimal via str().
- Sum only same-currency, same-arm values; report included/excluded attempt counts.
- The LiteLLM payload value and the provider-reported `usage.cost` are recorded as separate fields;
  they are never merged.

## (f) Run validity

- Per arm: one fresh dedicated key (usage 0 before, limit <= USD 0.05); no fallbacks; no retries;
  no BYOK; temperature 0; max_tokens 8; stream false.
- Workload: frozen 6B-OR file, sha256 2b986ccfd0f23cb0c8d6ea2f87a38358d55760ffe79a81b5fa541c08ab90f24f
  (E1 raw/527).
- LiteLLM pinned at 1.100.1 with `LITELLM_LOCAL_MODEL_COST_MAP=true`; openai SDK pinned at 2.20.0
  for the arm-4 route (E1 raw/520).
- Arm routes are frozen: arm 1/2 via `litellm.completion` on the OpenRouter route; arm 4 via
  `litellm.completion` with provider `openai`, `api_base=https://openrouter.ai/api/v1` and
  `extra_body={"usage": {"include": True}}` (E1 raw/525/526); arm 3 via the repo's direct
  OpenRouter path with the frozen 6B-OR spec (E1 raw/524).
- Model map status is re-checked before each arm and recorded (E1 raw/523/526).
- Any deviation voids the arm and is reported as a protocol violation (INCONCLUSIVE).

## (g) Deliverable

One decision note per run: per-arm B_naive, B_strong status, key_delta, tolerance, provider
usage.cost sum (arm 3), rule status, classification, outcome row, and the raw evidence manifest.
Exact decimal strings for money. Published numbers are measured values only; the section-7
prediction is never edited after execution.

## Amendment v2.1 (written before the witness push; applies to sections (d) and (f))

- Arm 4 is split into 4a and 4b. 4a: litellm.completion with provider openai, api_base=https://openrouter.ai/api/v1, model openai/gpt-oss-safeguard-20b, WITHOUT extra_body (typical configuration). 4b: the same call WITH extra_body={"usage": {"include": true}}. The frozen-route sentence in (f) applies to 4b as written and to 4a with extra_body omitted; neither is a protocol violation.
- The outcome row for arm 4 in (d) is evaluated separately for 4a and for 4b. The experiment-level rule in (d) is evaluated over arms 1, 4a and 4b (arm 2 is the control, arm 3 the reference).
- Five dedicated keys (arms 1, 2, 3, 4a, 4b), each with limit <= USD 0.05. Run order: 2, 1, 4a, 4b, 3. Total authorized spend 0.00659775 USD.
