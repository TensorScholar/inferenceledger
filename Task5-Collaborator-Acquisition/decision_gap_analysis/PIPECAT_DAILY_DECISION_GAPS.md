# Pipecat / Daily — decision gap analysis

**Reviewed:** 2026-09-25 UTC  
**Scope:** internal, public-source review; no external activity  
**Existing screening state:** `SCREENING_REQUIRED` ([screening](../screening_round2/PIPECAT_DAILY_SCREENING.md); [round-2 summary](../screening_round2/SUMMARY.md))  
**Final classification:** `REMAIN_SCREENING_REQUIRED`

This is a focused companion to the [earlier Pipecat decision-gap record](PIPECAT_DECISION_GAPS.md). It does not replace that record, change the existing candidate state, qualify a collaborator, or authorize contact. The [Task-5 acquisition protocol](../../docs/18_TASK5_EXTERNAL_PILOT_ACQUISITION.md) governs any later intake or pilot.

## 1. Current public signal

The [PhoneBench Alpha 1 results](https://www.pipecat.ai/benchmarks/phonebench-alpha-1) compare phone-assistant dialogue and tool calling across 15 models. Its published rows put PhoneLLM 30B Alpha 1 at **72.3%** aggregate score, approximately **600 ms** P95 time-to-first-answer-token, and **$0.0025** estimated cost per conversation minute; GPT-5.6 Terra scores **72.4%**, **1,957 ms**, and **$0.0347** respectively. Those values describe the benchmark, not an identified customer's incumbent, measured full-call latency, or actual billing. The benchmark says the full harness and methodology will be published as it matures.

The [Daily release announcement](https://www.daily.co/blog/announcing-pipecat-phonellm-alpha-1/) describes ongoing training for low-latency voice agents, general voice-to-voice and LLM first-answer-token targets, serving/concurrency experiments, and model customization with enterprise customers. The [public model card](https://huggingface.co/pipecat-ai/phonellm-alpha-1) makes the released model inspectable. None identifies a specific, still-open operational switch on an approved external workload.

## 2. Possible bounded inference decision

**Hypothesis, not an identified active case:** an accountable owner of one defined phone-agent flow could decide whether to keep its specified incumbent model and serving policy or deploy a specified PhoneLLM configuration, while holding the rest of the voice pipeline fixed or explicitly including each changed component in the decision. The owner would predeclare tool-call and dialogue-quality floors, critical segments, end-to-end latency, reliability, and all-in economics, then approve, reject, or defer the substitution.

The public GPT-5.6 Terra row is an illustrative **benchmark comparator only**. Neither that model nor the public Modal serving example may be assigned as a live baseline/candidate bundle without owner confirmation. The published serving optimizations are work already described, not evidence of an outstanding deployment decision.

## 3. Active decision assessment

**Not established.** A released model, active model-development program, and comparative benchmark support technical relevance. They do not identify a prospective migration, serving-default change, or customer adoption choice that a named function currently needs to decide. Daily's statement about work with enterprise customers does not establish any customer's unresolved choice, permission, or interest in a Task-5 study.

At the narrow **contact-preparation** gate, the missing fact is a credible prospective *specific* decision attached to a workload and plausible accountable function. This review does not require private intake data before an internal preparation stage, but the current public signal does not clear that narrower decision-context gate either. A later public statement or independently supplied legitimate, nonprivate fact could change this assessment.

## 4. Baseline and candidate visibility

| Component | Visible | Unknown for a consequential choice |
| --- | --- | --- |
| Baseline | GPT-5.6 Terra is a named PhoneBench comparator. | Which model, provider, prompt/tool policy, settings, retries and fallbacks a real workload currently uses. The comparator is **not** a verified incumbent. |
| Candidate | PhoneLLM Alpha 1 weights and an example of optimized serving are public. | Exact version, provider/hardware, serving parameters, pricing/accounting identity, rollout and fallback for the owner's candidate. |
| Comparison unit | Aggregate benchmark model rows are visible. | The approved workload, critical segments, full STT/LLM/TTS pipeline, what changes between arms, and who could act on the result. |

## 5. Requirements visibility

| Requirement | Publicly visible | Missing for an owner decision |
| --- | --- | --- |
| Quality | PhoneBench aggregate scores and descriptions of judge criteria, including tool use and dialogue. | Owner-approved quality floor, permitted harm, critical-segment constraints, evaluator controls, and practical decision margin. A 0.1-point aggregate gap is not proof of workload equivalence. |
| Latency | Benchmark P95 first-answer-token figures; Daily describes general voice-to-voice and model-time targets. | Actual paired end-to-end P95/P99 or other required tail metrics, workload-specific SLO, geography/concurrency conditions, and a latency margin. |
| Cost | Benchmark estimated per-minute figures; Daily describes API-price and GPU-utilization/concurrency assumptions. | Actual workload/token/cache patterns, provider bills or approved cost estimation, pricing identity, retries/fallbacks, currency, and owner-approved economic limit. |
| Reliability | Benchmark includes some tool behavior in judged quality. | Availability, timeout/error, failed and retried attempts, fallback behavior, operating conditions, and hard failure thresholds. |

General engineering targets and benchmark estimates cannot be promoted to prospective, owner-approved decision requirements.

## 6. Evidence availability

**Public:** aggregate benchmark table, description of LLM-judge calibration against human labels, reported first-token metric and estimated-cost methodology, model weights/card, Daily's cost-model discussion and serving assumptions. These permit technical inspection of a *published comparison*.

**Not supplied:** full PhoneBench harness/methodology and item-level cases or judge outputs on the cited page; any owner-approved paired workload and selection procedure; independent adjudication controls; actual provider-attempt and end-to-end latency records; workload-specific pricing/billing evidence; and a competent conventional comparator with materially equivalent access to permitted evidence. Generating another leaderboard comparison would not establish the Task-5 research outcome for a real migration decision.

## 7. Owner/function plausibility

The Pipecat/Daily model-training, benchmark, voice-agent engineering, or inference-serving function plausibly owns the public work. No reviewed source establishes which function owns a *particular unresolved substitution* or could approve its workload, requirements, privacy handling, or conventional comparison. Enterprise customers mentioned in the announcement are neither identified decision owners for this candidate nor implicitly consenting participants. No person is inferred as a contact.

## 8. Contact accessibility

The [Pipecat repository](https://github.com/pipecat-ai/pipecat) and the [Discord link on the official benchmark page](https://www.pipecat.ai/benchmarks/phonebench-alpha-1) are verified public technical/community routes. The Daily announcement includes a general invitation to talk about building agents. These routes demonstrate project accessibility, **not** that an inquiry about a specific inference decision would reach its accountable owner or that any conversation is invited under the Task-5 protocol. No route was used, no form was submitted, and no message was prepared.

## 9. Privacy and evidence-sharing feasibility

**Unknown for decision-grade evidence.** Open model weights and published aggregates can be inspected, but they convey no right to reuse or publish underlying benchmark cases, labels, voice recordings, customer transcripts, production traces, or proprietary prompts and tools. A future owner would need to approve data provenance and selection, consent, redaction/transformation and retention, a private raw-evidence location or sanctioned summary, and evidence-access parity for the strong conventional comparator. If only public aggregates can be used, the case may remain a benchmark study rather than a valid external Task-5 decision. This assessment does not request, receive, or generate private evidence.

## 10. Blocking gaps and minimum revisit condition

| Gap | Why it blocks progress now or later |
| --- | --- |
| **Specific unresolved decision tied to one workload** | **Immediate contact-preparation blocker:** the benchmark does not identify an operational action awaiting approval, rejection, or deferral. |
| **Accountable owner function for that decision** | **Immediate contextual blocker:** public project teams are plausible, but no function is linked to the particular choice. |
| Owner-confirmed incumbent and candidate configurations | Needed for a bounded decision; neither leaderboard row establishes a live incumbent. Exact configurations are later intake facts. |
| Predeclared quality, latency, cost, and reliability requirements | Needed for a valid Task-5 intake, not a prerequisite to read-only public research. |
| Approved workload/evaluator, representative evidence, cost/reliability traces, and conventional evidence parity | Needed for decision-grade comparison and the later protocol; not established by public aggregate scores. |
| Consent, rights, privacy, retention, and shareable evidence boundary | Needed before any intake involving customer workloads or private material. |
| Appropriate owner-reaching public technical route | GitHub and Discord are public community routes; suitability for a specific accountable owner remains unverified and would require separate review before any possible contact. |

**Revisit for contact preparation** if a current public source or independently supplied legitimate, nonprivate fact identifies a specific, still-open PhoneLLM-versus-incumbent adoption/serving-policy decision, a defined workload, and a plausible accountable technical function. Assess a suitable public route separately. Do not assume the deeper intake facts are resolved by the existence of a route. If a later case consists solely of a historical model launch or leaderboard, it does not meet this decision-context test. No hard, permanent protocol disqualifier has been established for a different, future owner-backed case.

## Final classification

**REMAIN_SCREENING_REQUIRED**

The public comparison is unusually concrete but lacks a currently unresolved, owner-bound operational decision. This preserves the earlier [decision-gap conclusion](PIPECAT_DECISION_GAPS.md) and the existing screening record. It does not authorize contact preparation, contact, qualification, or a Task-5 intake.

## Validation

- No contact made, message sent, form submitted, or community channel used.
- No outreach, collaborator record, or candidate intake created.
- No pilot created, frozen, or executed.
- No new experimental or private evidence generated; only existing public material was reviewed.
- Task-5 status unchanged: preparation `STARTED`; concrete pilot `NOT FROZEN`; execution readiness `BLOCKED — EXTERNAL FACTS REQUIRED`; execution `NOT STARTED`; external decision-value evidence `NOT_STARTED`.
