# Task-5 decision gaps — Vapi

**Reviewed:** 2026-09-25 UTC  
**Existing candidate state:** SCREENING_REQUIRED ([source screening record](../screening_round2/VAPI_SCREENING.md), unchanged)  
**Decision-gap outcome:** **ADVANCE_TO_CONTACT_PREPARATION** — an internal preparation recommendation only

Contact preparation means researching the functional role, checking whether a public technical route is suitable, and defining honest questions. It does not authorize contact, assert an open decision, create an intake, or qualify a collaborator. The stricter intake and pilot requirements in the [Task-5 acquisition package](../../docs/18_TASK5_EXTERNAL_PILOT_ACQUISITION.md) remain unmet.

## Current public signal

Vapi's [September 23, 2026 Jev experiment post](https://vapi.ai/blog/early-experiment-with-jev) describes a prototype that scores a proposed assistant response against a developer-defined rule before the response is spoken. Prompt instructions are the existing first guardrail; adding a separate Jev response check is the experimental change. The post reports catching “at least three out of four” rule-violating responses in an early test, explains the risk of audible false interruptions, and recommends representative evaluation before active checks. It says the checker can run in parallel with TTS, but reports no full-call latency or cost result. Jev is described as an early-access model developed by TypeSafe AI. Vapi's [Community page](https://vapi.ai/community) points to a general Discord route.

This establishes a recent bounded *experiment*. It does not establish a currently open Vapi deployment decision, production use, decision authority, interest in InferenceLedger, or permission to share call data.

## Why it is relevant

One voice flow and one response-level rule could form a bounded execution-policy choice: keep a specified prompt-only baseline or add a specified Jev check. The decision would need to account for missed violations, false interruptions, end-to-end speech latency, incremental inference cost, failures, and fallback. A real owner could approve, reject, defer, or constrain the change under requirements fixed before the comparison. The published checker cannot validate tool correctness or knowledge-grounded claims unless those inputs are provided; the prospective case must stay within a rule judgeable from the response.

## Missing decision facts

| Required fact | Public boundary | Why the gap matters |
| --- | --- | --- |
| Present, unresolved operational choice | The blog describes an early prototype, with no stated release gate or pending decision. | A completed experiment or generic interest in guardrails cannot become a Task-5 owner decision retrospectively. |
| Owner action and scope | No named voice flow, traffic segment, rule, release action, or decision date is supplied. | A prospective decision must have a bounded approve/reject/defer/constrain action. |
| Exact baseline and candidate | Prompt-only versus prompt plus Jev is conceptually visible; prompt/model versions, rule text, threshold, TTS interaction, retries, timeouts, and fallback are not. | Without controlled configurations, observed changes cannot be attributed or reconstructed. |
| Owner-approved requirements | No predeclared miss/false-interruption limits, critical segments, full-call latency SLO, reliability constraint, or all-in cost limit is published. | An early detection count cannot define acceptable harm or justify a later threshold. |

These facts are prerequisites for **Task-5 intake and a real comparative case**, not prerequisites for internal contact preparation.

## Missing owner facts

- The functional lead with operational authority over a guardrail rollout and the right to approve or decline one bounded change is unknown. A public experimenter or article author is not thereby the decision owner.
- Whether that function can approve an external technical discussion, workload use, evaluation requirements, a conventional comparator, privacy terms, or any spend is unknown.
- The Community page verifies a public general route; it does not show that the channel reaches the decision function or accepts this kind of inquiry. Route suitability is a question for internal preparation, not proof of access.
- Vapi's willingness to discuss a case is unknown and must not be asserted.

## Missing evidence facts

- Representative evaluation population, prospective selection and exclusions, item identities, rule/response pairs, reference labels, and critical segments are absent. The early “three out of four” statement does not supply a test-set denominator, false-positive rate, or uncertainty.
- The evaluator, known-good/known-bad controls, calibration, blinded grading where feasible, and independent adjudication procedure are unspecified.
- Item-level baseline/candidate outcomes, false interruptions, missed violations, full voice-to-voice p50/p95 latency, the Jev/TTS overlap, and failure/timeout behavior are not public.
- Jev inference cost, ancillary billable calls, retries/fallback attempts, pricing identity, and observed versus estimated accounting are unknown.
- The competent conventional decision workflow and its access to materially equivalent traces, labels, latency and cost evidence are not identified. A public blog result is not Task-5 evidence.

## Missing privacy facts

- Callers' consent and the right to select, retain, transform, or share any representative audio/transcript/response set are unknown. Sensitive medical or financial examples in the post do not authorize use of real customer content.
- The data boundary for invoking the early-access third-party Jev model, including permitted payloads, processor terms, and retention, is unknown. This is a question, not a claim that data were transferred.
- A policy for raw/private storage, redaction, deterministic integrity references, permitted sanitized Git artifacts, and evidence access for both decision workflows is absent.
- If a safe transformed workload removes the rule context that determines false positives, it would not preserve the relevant decision; transformation fidelity would need owner approval.

## Minimum conditions required before contact preparation

The internal preparation threshold is lower than the later intake threshold. Based on the reviewed public sources:

| Preparation condition | Assessment |
| --- | --- |
| A recent, specific inference change with a coherent baseline and candidate | **Met for internal preparation:** one response-rule check added to prompt instructions. The live operational choice remains unverified. |
| A plausible technical function and a public technical/community route to research | **Met for internal preparation:** voice-pipeline/guardrails engineering and Vapi Community. Reachability of an accountable owner remains unverified. |
| A potential Task-5 shape without a known hard disqualifier | **Met provisionally:** a one-rule execution-policy change fits the bounded scope if a real owner, acceptable requirements, and evidence path later exist. |
| Ability to frame any later discussion without private evidence or assumed interest | **Met:** only the relevance of this class of tradeoff and whether an external technical discussion is appropriate could be explored after a separate contact gate. No message is drafted here. |

**Conclusion — ADVANCE_TO_CONTACT_PREPARATION.** No additional private fact is required merely to research a role and route internally. The missing decision, owner, evidence, and privacy facts above block formal intake, qualification, pilot creation, and any claim about Vapi's current need. A fit-for-purpose route and a separate human send review would still be needed before any future contact. This document does not modify the existing SCREENING_REQUIRED record or the Task-5 project status.

## Validation

- No contact or external communication; no message or form submission.
- No outreach activity or message draft created.
- No collaborator, candidate intake, or pilot created.
- No private data, calls, measurements, or new Task-5 evidence generated.
- Task-5 project status and the existing candidate screening record remain unchanged.
