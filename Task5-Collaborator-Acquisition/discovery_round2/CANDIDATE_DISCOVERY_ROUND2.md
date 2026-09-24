# Task-5 candidate discovery — round 2

**Reviewed:** 2026-09-24 UTC  
**Repository:** `TensorScholar/inferenceledger`  
**Scope:** public-source discovery only; no contact or candidate qualification

This review looks for a bounded inference/model choice, measurable tradeoffs, and a public technical channel. A recommendation of `SCREENING_REQUIRED` means only that the candidate merits further internal screening against Task-5 requirements. `IDENTIFIED` records a relevant signal with a material gap. `REJECT` means the documented case does not meet this round's bar. None of these labels means contact, collaboration, or qualification.

Scores are qualitative, on a 1–5 scale: 1 = weak or absent public support; 3 = partial; 5 = explicit and strong. Evidence scores assess what's public, not whether a result is independently validated. For each candidate, current owner decision, workload rights, requirements, evaluator, privacy, and comparator parity remain unknown unless explicitly stated.

## 1. Vapi — voice-agent platform

**Public sources**

- [Fast decisions alongside voice AI: early experiments with Jev](https://vapi.ai/blog/early-experiment-with-jev) (Vapi blog, 2026-09-23)
- [Vapi community](https://vapi.ai/community) (official page links to its Discord community)
- [Vapi performance metric methodology](https://docs.vapi.ai/assistants/model-intelligence/metrics-methodology)

**Exact public signal**

The article describes an early prototype that applies a separate Jev decision check to an assistant response before the response is spoken. It contrasts the existing prompt instruction as the first guardrail with adding a response-level check that runs in parallel with text-to-speech. In one early test, the check caught “at least three out of four” rule violations. The authors note false positives can interrupt a caller, say a representative evaluation set should precede active use, and explicitly say more experiments are needed for adjacent ideas such as voicemail detection and endpointing.

**Possible bounded decision**

For one voice flow and one response-level rule, decide whether to add the Jev check alongside the existing prompt-only control. Compare rule-violation recall and false interruption rate, plus end-to-end time-to-first-audio and per-call cost, against limits fixed before evaluation. Keep the scope to content in the proposed spoken response; tool correctness and knowledge-grounded truth are outside what the described response-only checker can establish.

**Unknowns**

- Whether Vapi still has an open product or release decision for this guardrail, and which function owns it.
- The test's sample size and composition, violation denominator, precision/false-positive rate, and uncertainty.
- Added p50/p95 latency and full per-call cost in a representative conversation, including TTS overlap and any retry behavior.
- Whether the intended workload and any traces can be used with permission; whether a competent incumbent workflow and evaluator can inspect equivalent evidence.
- The post reports no compliance guarantee. The result must not be represented as proof of safety for medical, financial, or other sensitive uses.

**Contact accessibility assessment**

Strong public technical visibility: the post describes a Vapi technical team's experiment, its documentation exposes measurement definitions, and the official Community page points to a developer Discord. This is a public community route, not a verified direct route to the decision owner; team response or participation must not be assumed.

**Scores:** decision clarity **5/5** · evidence availability **4/5** · contact accessibility **4/5**  
**Recommendation: `SCREENING_REQUIRED`** — clearest recent in-progress inference decision and a public technical community path. The early result is small and incomplete; it does not establish an approved deployment or successful guardrail.

## 2. Pipecat / Daily — open-source real-time voice-agent project

**Public sources**

- [PhoneBench Alpha 1: phone-assistant tool calling and dialogue](https://www.pipecat.ai/benchmarks/phonebench-alpha-1) (2026-08-27)
- [PhoneLLM Alpha 1 model card](https://huggingface.co/pipecat-ai/phonellm-alpha-1)
- [Public Pipecat repository](https://github.com/pipecat-ai/pipecat) and the benchmark page's [Discord community link](https://discord.gg/pipecat)

**Exact public signal**

PhoneBench compares 15 models on multi-turn phone-assistant dialogue and tool calling, with judged task quality, time-to-first-answer-token, and estimated cost per minute. The published table reports PhoneLLM 30B Alpha 1 at 72.3% versus GPT-5.6 Terra at 72.4%; P95 first-token latency of approximately 600 ms versus 1,957 ms; and estimated cost of $0.0025 versus $0.0347 per minute. The article headline calls the PhoneLLM cost reduction “roughly 94%”; the listed prices imply about 93% lower cost. PhoneLLM is a newly released fine-tune of Nemotron 3 Nano, and the team describes ongoing work on open-weight models for voice workloads.

**Possible bounded decision**

For one narrowly defined phone-agent workload, decide whether PhoneLLM Alpha 1 should be recommended or used instead of GPT-5.6 Terra (or another fixed incumbent) under predeclared tool-call correctness, task outcome, latency, and full cost requirements. A specific customer or Pipecat product path would have to supply the actual decision and incumbent; the public benchmark alone does not prove one exists.

**Unknowns**

- Whether Pipecat/Daily has an active adoption, default-profile, or release decision for PhoneLLM, rather than a completed public model comparison.
- The benchmark page says the full harness and methodology will be published as PhoneBench matures. Cost combines hosted API list pricing with modeled GPU serving costs; these are not equivalent to measured bills.
- Judge-panel validity, raw item-level results, task population representativeness, evaluator errors, and whether the candidate workload matches an actual operational decision.
- Actual provider/hardware configuration, concurrency, retries, failure accounting, and end-to-end latency under the chosen workload.
- Workload, trace, and comparator evidence permissions; owner and privacy approval.

**Contact accessibility assessment**

High public technical visibility: the benchmark is from the Pipecat/Daily team, the project has a public GitHub repository and issue tracker, and the benchmark page links a developer Discord. These routes are not proof that maintainers will accept a Task-5 study or that they own an open deployment decision.

**Scores:** decision clarity **4/5** · evidence availability **4/5** · contact accessibility **5/5**  
**Recommendation: `SCREENING_REQUIRED`** — bounded model alternatives, public measurements, and open technical channels are visible. Screening must establish whether there is an actual prospective choice and a decision-relevant workload; the published benchmark is not itself an operational migration.

## 3. OpenHands — open-source coding-agent project

**Public sources**

- [Introducing the OpenHands Index](https://www.openhands.dev/blog/openhands-index) and [The OpenHands Index: 3 Months Out](https://www.openhands.dev/blog/openhands-index-3-months-out)
- [Simple, In-conversation Model Choice in OpenHands](https://www.openhands.dev/blog/model-choice-llm-profiles)
- [OpenHands community](https://www.openhands.dev/community); the Index post invites discussion in its Slack `#dev-agent` channel and issues on the [Index results repository](https://github.com/OpenHands/openhands-index-results)

**Exact public signal**

The OpenHands Index is described as continuously updated and compares models across five software-engineering task areas, measuring task performance, cost, and runtime. The workload categories were informed by OpenHands Cloud production traffic. The team says it plans to add models as they are released. Its model-choice feature also exposes model profiles for tasks where capability, cost, and latency differ.

**Possible bounded decision**

For one task family such as repository issue resolution, decide which model/profile OpenHands should recommend as the default: a higher-capability model versus a cheaper or faster candidate, using the Index's fixed task set and predeclared success, cost, and runtime limits. This is a possible model-recommendation decision; the public material does not show a current internal production migration by OpenHands.

**Unknowns**

- Whether model recommendation/default policy is currently open for any one task family, and whether a product owner can act on the result.
- Whether benchmark tasks, outcomes, model runs, and cost/latency records can be supplied with stable identities and equivalent access to a conventional evaluator.
- Current index version and per-task evidence completeness; community-interest in new benchmarks does not establish an active operational decision.
- Independent evaluator agreement, failure/retry accounting, privacy/retention limits, and decision thresholds.

**Contact accessibility assessment**

Very strong public access for technical discussion: the project directs model developers and benchmark builders to a public Slack channel, result-repository issues, and its open benchmark code. This is an explicit research/community route, although it does not establish interest or a particular decision owner's authority.

**Scores:** decision clarity **3/5** · evidence availability **5/5** · contact accessibility **5/5**  
**Recommendation: `IDENTIFIED`** — strong fit on public evidence and accessibility, but the public signal is model benchmarking and recommendation, not a verified active inference change by an accountable owner. Re-screen if a specific prospective default/profile choice becomes public.

## 4. Cedana — GPU checkpoint and inference infrastructure

**Public sources**

- [Can LLM inference scale to zero without paying for warm replicas?](https://cedana.com/blog/scale-to-zero-llm-inference/) (2026-08-12)
- [Cedana open-source repository](https://github.com/cedana/cedana)
- [Cedana contact page](https://cedana.com/connect/) (public route is demo-oriented)

**Exact public signal**

The engineering article frames the warm-replica versus scale-to-zero choice around first-request latency and idle GPU cost. It reports four frontier models started from scratch on one 8×B200 node in 564–2,051 seconds, versus 57–70 seconds when restoring a checkpoint of the initialized worker. It estimates that a continuously warm 8-GPU B200 replica costs roughly $23,040–$38,534 per 30-day month at the listed GPU rates it cites. The article explicitly says a sub-second interactive endpoint cannot wait for a roughly one-minute restore, while some batch or agent workloads may be able to.

**Possible bounded decision**

For one specified inference endpoint with a measured request-arrival pattern and first-response budget, decide whether to keep a warm replica or checkpoint the initialized worker off-GPU and restore on demand. Compare p95/p99 first-response latency, timeout/error rate, idle GPU spend, storage/network restore cost, and capacity recovery against predeclared limits.

**Unknowns**

- Whether Cedana or an identified user has an open operational decision to change a real inference endpoint; the article's benchmark is not proof of a live deployment migration.
- End-to-end restore times from the actual durable/network store: the published 57–70 seconds are from checkpoints read from node-local tmpfs, and the article says disk/network restore can differ.
- Representative traffic, cold-start frequency, concurrency, failed restores, actual contracted GPU/storage prices, and permitted evidence access.
- The company provides an OSS GitHub project and generic public contact path, but the contact page is demo-oriented; a research/technical route to the relevant function is not verified.

**Contact accessibility assessment**

Moderate-to-low: public code, contribution material, and issue tracker provide technical visibility; the company's public contact page is demo-oriented and no research/community channel to the inference team was verified. The issue tracker should not be treated as a study invitation.

**Scores:** decision clarity **4/5** · evidence availability **4/5** · contact accessibility **2/5**  
**Recommendation: `IDENTIFIED`** — the measured architecture choice is unusually concrete, but an active owner decision and an appropriate public contact route are not established. It is a weaker access fit than Vapi, Pipecat, or OpenHands.

## 5. Retell AI — voice-agent platform

**Public sources**

- [Stronger, Smarter Call Reliability: ASR + LLM Fallbacks](https://www.retellai.com/blog/asr-llm-fallbacks) (2026-08-11)
- [Retell public community forum](https://community.retellai.com/)

**Exact public signal**

Retell describes a current ASR fallback that checks processing lag every 100 ms and starts failover when unprocessed audio backlog exceeds five seconds, with a roughly 20-second stabilization period. For LLMs, it describes selecting lower-latency deployments, cutting high-error deployments, retrying a slow request elsewhere, and changing models if a model fails across deployments.

**Possible bounded decision**

One possible A/B would compare proactive lag-triggered fallback at the stated threshold with a fixed failure-only fallback policy on one voice-call segment, measuring transcript continuity, false failovers, call outcome, p95 response latency, and cost. The source, however, describes a current feature and does not publish that comparison or evidence that the threshold is still under review.

**Unknowns**

- No active prospective change, incumbent/candidate release decision, or owner action is documented.
- No comparative results for call completion, transcription quality, interruption, latency, or added cost are reported in the article.
- No decision-specific workload or threshold requirements are given.

**Contact accessibility assessment**

Good public technical visibility through Retell's developer forum, public GitHub organization, and technical articles. Accessibility does not resolve the absence of a current measured decision.

**Scores:** decision clarity **2/5** · evidence availability **2/5** · contact accessibility **4/5**  
**Recommendation: `REJECT`** for this round — the public source explains an already implemented fallback system but gives no measured baseline/candidate comparison or currently open decision. Reconsider only with a new public prospective signal.

## Research boundary

- Public statements above are attributed to their publishers and are not independently verified pilot outcomes.
- No candidate's interest, willingness, owner authority, workload permission, or Task-5 suitability is inferred.
- Any model, cost, or latency figures are bounded to the cited publisher's disclosed benchmark or experiment; they are not InferenceLedger measurements.
- No messages, public forms, forum posts, issue comments, or community messages were sent or created.
