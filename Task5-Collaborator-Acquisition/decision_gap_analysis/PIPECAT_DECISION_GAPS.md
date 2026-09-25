# Task-5 decision gaps — Pipecat / Daily

**Reviewed:** 2026-09-25 UTC  
**Existing candidate state:** SCREENING_REQUIRED ([source screening record](../screening_round2/PIPECAT_DAILY_SCREENING.md), unchanged)  
**Decision-gap outcome:** **REMAIN_SCREENING_REQUIRED**

This is public-source analysis only. A model release, benchmark, open repository, or community route does not establish a collaborator, a live adoption decision, workload-use permission, or a qualified Task-5 case. See the [Task-5 acquisition package](../../docs/18_TASK5_EXTERNAL_PILOT_ACQUISITION.md) for the separate intake and pilot requirements.

## Current public signal

The [PhoneBench Alpha 1 table](https://www.pipecat.ai/benchmarks/phonebench-alpha-1) compares 15 models on phone-assistant tool calling and dialogue. It reports PhoneLLM 30B Alpha 1 at 72.3% versus GPT-5.6 Terra at 72.4%, approximate P95 first-answer-token latency of 600 ms versus 1,957 ms, and estimated $0.0025 versus $0.0347 per conversation minute. Hosted costs use API list pricing and self-hosted costs use modeled GPU serving; the page says the full benchmark harness and methodology will be published later.

Daily's [August 27 PhoneLLM announcement](https://www.daily.co/blog/announcing-pipecat-phonellm-alpha-1/) adds ongoing model-training work, public weights and a cost-model spreadsheet, serving/concurrency assumptions, and general voice-agent targets of about 1,500 ms P95 voice-to-voice and 650 ms LLM time-to-first-answer-token. It also says the team trains use-specific models with enterprise customers' production traces. These are public program and engineering signals. They do not identify an open PhoneLLM-versus-incumbent adoption decision for a particular owner and workload. Public project/community routes are the [Pipecat repository](https://github.com/pipecat-ai/pipecat) and the Discord link on the PhoneBench page.

## Why it is relevant

For an actual phone-agent workload, an owner might decide whether to replace a fixed incumbent model/configuration with PhoneLLM under predeclared task quality, tool correctness, full-call latency, reliability, and all-in cost limits. PhoneBench makes the model-level tradeoff unusually concrete, and public weights make the candidate inspectable. The published GPT-5.6 Terra row is a **benchmark comparator**, not proof that it is any owner's incumbent. The ongoing customer-specific model-training program is not itself a bounded open migration decision.

## Missing decision facts

| Required fact | Public boundary | Why the gap matters |
| --- | --- | --- |
| Specific prospective adoption or serving-policy decision | PhoneLLM was released and benchmarked; no open decision to switch a defined workload or default to it is identified. | Without an unresolved operational action, repeating PhoneBench would be a benchmark exercise rather than Task-5 decision-value validation. |
| Workload and incumbent | No identified phone-agent flow, critical segment, currently used model, or approved owner baseline is tied to the published PhoneLLM row. | GPT-5.6 Terra cannot be declared the incumbent from the leaderboard. |
| Exact candidate delta | PhoneLLM weights are public; intended provider/hardware, serving stack, prompts, tools, sampling, caching, retries/fallbacks, and rollout are not tied to a live choice. | Model, serving, and pipeline changes must be separated or declared as one bounded bundle. |
| Decision requirements | General latency targets and benchmark scores/costs are public; owner-approved quality, reliability, tail-latency, cost, segment, and practical decision margins are absent. | Generic engineering targets cannot be retrofitted as a particular owner's preregistered gate. |

The first two gaps are decisive for **contact preparation**: no reviewed public source connects a named model comparison to an ongoing operational choice that a plausible external owner could act on.

## Missing owner facts

- The PhoneLLM/model-training and benchmark engineering functions are visible, but their authority over a specific product or customer's deployment decision is not established.
- No accountable workload owner is identified as considering PhoneLLM as a replacement for a named incumbent. Daily's statement that it works with enterprise customers does not supply a customer's decision, consent, or willingness.
- Github issues and the public Discord are technical/community routes, not proof of access to a decision owner or an appropriate Task-5 discussion path.
- Who could approve requirements, evidence handling, a conventional comparator, adjudication, and any paid execution remains unknown.

## Missing evidence facts

- PhoneBench publishes aggregates and a benchmark cost model. As of this review, its page says the full harness and methodology will follow; item-level cases, references, judge outputs, controls, uncertainty, and failure accounting are not established by the public table.
- The Daily cost-model spreadsheet and concurrency assumptions improve transparency about estimates, but do not establish actual bills or all economically relevant attempts for an owner's workload. Utilization, cache behavior, retries, and hardware pricing may differ.
- Published first-token P95 and general voice-to-voice targets do not measure end-to-end tail latency for a paired incumbent/candidate deployment on the same decision-relevant flow.
- Reliability and failure constraints, evaluator version/calibration, independent adjudication, workload selection and immutable identity, and a strong conventional comparator with equivalent evidence access remain unverified.

## Missing privacy facts

- The public model weights and benchmark aggregates do not establish rights to reuse underlying tasks, reference answers, judge labels, or enterprise production traces.
- Consent, retention class, redaction/transformation policy, approved private raw location, and any permitted sanitized Git evidence are unknown for an actual owner workload.
- If proprietary customer cases cannot be shared, a different owner-approved workload would need a documented selection and fidelity argument; public PhoneBench alone would not supply an external decision owner or consent.
- The conventional workflow would need access to materially equivalent permitted evidence without disclosing protected content.

## Minimum conditions required before contact preparation

Internal preparation does **not** require all private intake facts. It does require a credible prospective case, beyond a completed public comparison:

| Preparation condition | Assessment |
| --- | --- |
| A public or independently supplied nonprivate signal that one specific PhoneLLM-versus-incumbent adoption, serving-default, or model-policy choice is still open | **Not established. This is the present blocking fact.** The source shows a released model and ongoing training work, not that particular owner action. |
| A bounded workload/change hypothesis linked to that choice | **Not established:** the public GPT-5.6 Terra comparison is not an operational baseline. |
| Plausible technical function and public route for internal mapping | **Present:** Pipecat/Daily engineering, GitHub, and Discord; reachability of the decision owner is unknown. |
| No known hard protocol disqualifier | **No hard disqualifier demonstrated:** a real future model substitution could fit Task 5. |

**Conclusion — REMAIN_SCREENING_REQUIRED.** Revisit if a later public statement or independently supplied legitimate fact identifies a still-open, consequential adoption choice and a plausible owner function. Exact metrics, consent, and private data rights can then be investigated at the appropriate later gate; none may be assumed. No route was used, and the existing SCREENING_REQUIRED record and Task-5 project status remain unchanged.

## Validation

- No contact or external communication; no message or form submission.
- No outreach activity or message draft created.
- No collaborator, candidate intake, or pilot created.
- No private data, calls, measurements, or new Task-5 evidence generated.
- Task-5 project status and the existing candidate screening record remain unchanged.
