# IFStruct published-reference experiment

**Status:** executed; Change Gate `INCONCLUSIVE`.  
**Classification:** `PUBLISHED_REFERENCE`  
**Experiment id:** `ifstruct-json-mode-20260911`  
**Canonical report:** [ifstruct-json-mode-20260911/decision.md](../benchmarks/reports/ifstruct-json-mode-20260911/decision.md)

This note records why IFStruct was selected, which claims the experiment is
allowed to make, and the executed local result. It is not customer, production,
or invoice evidence.

## Selection

Candidates considered:

| Benchmark | Public / license | Fit to JSON-mode migration | Local 270m feasibility | Verdict |
| --- | --- | --- | --- | --- |
| IFStruct v1.0 | Apache-2.0; frozen 2000-item test set; pinned git revision | Structure-only scoring with published JSON Schema checks | Calibrated for tiny models; JSON subset can run locally | Selected |
| JSONSchemaBench | Mixed upstream licenses; constrained-decoding focus | Generic `json_object` is not JSON Schema enforcement | Many schemas too large for `gemma3:270m` | Rejected |
| Structured Output Benchmark (SOB) | Source datasets keep original licenses; value-level + multimodal | Same `json_object` ≠ schema-enforcement issue; measures value correctness IFStruct does not | 270m likely measures model capability, not the JSON-mode delta | Rejected |

IFStruct is selected because it is publicly released, Apache-2.0 redistributable,
versioned (`v1.0` / commit `1948dda22fb08bb1fe15eeb5332119d6087889ac`), has a
deterministic six-stage structure scorer, and matches InferenceLedger's
structured-output example without requiring an LLM judge.

## Subset

Complete IFStruct mixes JSON and YAML, and mixes bare lists with wrapper
objects. The candidate policy is LiteLLM `response_format={"type":"json_object"}`.
That mode cannot express YAML and typically cannot emit a bare JSON array.

Subset rule, locked before execution:

1. `output_format == json`
2. `require_wrapper_key is True`
3. sort by `(seed, entity_type)`
4. take the first 100 rows

This is a technical-applicability filter. It is **not** the official IFStruct
leaderboard protocol. Official scoring is unconstrained decoding over the full
2000-item JSON+YAML set.

## Scoring semantics

IFStruct measures **structure/format compliance**, not semantic quality:

- JSON parse
- optional fenced code block
- optional no-commentary
- wrapper object / key
- item count
- JSON Schema types, required fields, enums, numeric bounds, extraneous fields

A sample passes only if every stage produces zero errors. Schema `enum` and
numeric min/max are structural constraints, not free-form value grading.

`json_object` is **not** claimed to enforce the item JSON Schema.

## Migration

Baseline: prompt-only IFStruct prompts, `ollama/gemma3:270m`, temperature 0.0,
max_tokens 1024, no `response_format`.

Candidate: identical prompts/model/generation, plus
`response_format={"type":"json_object"}`.

Local reported cost remains `REPORTED_BY_EXECUTION_STACK` and is not invoice
evidence.

## Executed result

**FACT:** spec commit `d14a2e19443c72f58f9d21dcbf7e2694d85f12dd` at
`2026-09-11T01:21:41Z` precedes telemetry earliest `startTime`
`2026-09-11T01:22:32.043512Z`. Pre-registration evidence class is `GIT_PROVEN`.

**FACT:** 100/100 paired `workload_item_id` coverage. Baseline and candidate each
completed 100/100 local LiteLLM/Ollama requests with 0 transport failures and 0
retries. IFStruct structure pass rate was 0/100 on both arms. Change Gate
decision is `INCONCLUSIVE` because local reported cost is numeric zero with
zero paired-difference variance (2 inconclusive cost checks). Failure harm,
accepted-outcome harm, and mean successful-latency checks passed. Accepted-outcome
pass is a floor effect: both arms failed every structure check, so the 5% harm
bound cannot detect quality worsening.

The historical Mission 5 decision remains `INCONCLUSIVE`. Mission 5.1 records the
decision-safety gap and the future absolute-quality-floor contract in
[09 Absolute Quality Floor](./09_ABSOLUTE_QUALITY_FLOOR.md). It does not rewrite
this experiment's pre-registered policy or stored gate output.

This experiment does **not** establish that JSON mode improves IFStruct
structure quality, that `gemma3:270m` can satisfy IFStruct, official leaderboard
comparability, customer validity, or invoice validity.

## Claim boundary

This experiment may support compatibility with one published reference subset,
Git-proven pre-registration, deterministic IFStruct JSON scoring, and a
replayable local Change Gate decision.

It does not support customer validation, production reliability, provider
billing accuracy, official IFStruct leaderboard comparison, or commercial
validation.
