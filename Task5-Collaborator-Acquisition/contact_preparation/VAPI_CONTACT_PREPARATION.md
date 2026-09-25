# Vapi contact preparation — internal only

**Reviewed:** 2026-09-25 UTC  
**Candidate preparation recommendation:** ADVANCE_TO_CONTACT_PREPARATION  
**External action:** none authorized by this document

This file implements the internal preparation recommendation in [Vapi's decision-gap analysis](../decision_gap_analysis/VAPI_DECISION_GAPS.md) and its [summary](../decision_gap_analysis/SUMMARY.md). The [round-2 screening record](../screening_round2/VAPI_SCREENING.md) remains unchanged. Under the [Task-5 acquisition package](../../docs/18_TASK5_EXTERNAL_PILOT_ACQUISITION.md), a public experiment and a community route do not supply an accountable owner, a live decision, consent, or pilot evidence. This document contains no message draft or outreach instruction.

## 1. Candidate context

### Public signal

Vapi's [September 23, 2026 article](https://vapi.ai/blog/early-experiment-with-jev) describes an early prototype in which a Jev model checks a proposed voice-assistant response against one developer-defined rule before speech. Prompt instructions are the existing first guardrail; the prototype adds a response-level check that can run alongside text-to-speech. The article reports an early detection observation, warns that false positives can audibly interrupt a caller, and calls for representative evaluation before active checks. It does not say the prototype is in production or that a deployment decision is still open.

### Why Vapi is relevant

A narrowly specified choice between prompt-only control and prompt plus a response-level check could be a bounded inference execution-policy decision. For one voice flow and one rule, a real owner might need to balance missed violations, false interruptions, end-to-end latency, incremental cost, failure behavior, and fallback. Task 5 would require owner-approved prospective requirements and a comparison with a competent conventional decision workflow that has materially equivalent evidence access. This is a possible case shape, not a claim that Vapi has such a decision.

### What remains unknown

- Whether Jev evaluation for this response rule is still active and whether a consequential approve/reject/defer deployment choice exists.
- The exact voice flow, rule, incumbent prompt/model configuration, Jev version, check threshold, TTS interaction, timeout, retry, and fallback behavior.
- The operational owner, their authority, Vapi's willingness to discuss the topic, and an appropriate route to that function.
- Predeclared quality, false-interruption, reliability, full-call tail-latency, and all-in cost requirements.
- Representative workload provenance, evaluation controls, item-level outcomes, cost/attempt traces, and a strong conventional comparator.
- Rights to use or share call content, any third-party processing terms, consent, retention/redaction, and whether equivalent privacy-safe evidence access is possible.

## 2. Intended contact function

**Functional hypothesis only:** the Vapi voice-pipeline, guardrails, inference-platform, or applied-research engineering function responsible for evaluating and approving a response-check change. A separate data/privacy authority might be needed if an actual case later uses protected call content.

An article author or experimenter is not assumed to own a release decision. No private individual is identified, researched, or targeted in this package. Functional authority and appropriateness of an external discussion remain unverified.

## 3. Public contact and community routes

| Official public source | Verified fact | Limitation for this purpose |
| --- | --- | --- |
| [Vapi Community](https://vapi.ai/community) | The official page currently redirects to a public Discord invite. | [Vapi's support documentation](https://docs.vapi.ai/support) describes Discord as peer-to-peer developer help. Its existence does not establish a Vapi-team response, a route to the guardrail decision function, or an appropriate place for an external research inquiry. |
| [Vapi support documentation](https://docs.vapi.ai/support) | It publicly describes email support for Core/Pro/Premier packages and dedicated Slack for Pro/Premier customers. | Access depends on customer arrangements; no such entitlement or suitability for this technical discussion is established. Feature-request and bug-report routes described there are for different purposes. |

**Route assessment:** a public community path is verified, but no fit-for-purpose direct technical contact route to the possible decision owner is verified from the reviewed official pages. The route gap must be resolved in a separate internal send review. No Discord interaction, support request, form submission, or other external activity occurred.

## 4. First-conversation objective

If a suitable route is independently verified and contact is separately authorized, the sole objective of an initial conversation would be to learn whether this class of response-level inference tradeoff is still relevant to a real owner and whether an external technical discussion is appropriate. No collaboration, Task-5 intake, data transfer, evaluation, pilot, or favorable result should be requested or promised in that opening exchange.

This is an objective for internal review, not ready-to-send wording.

## 5. Questions to resolve before any intake

These are internal discussion topics **only if a conversation is separately authorized and occurs**. Do not send them as a questionnaire or request private artifacts at this stage.

1. **Is Jev evaluation still active?** Is the response-level rule-check experiment ongoing, concluded, or limited to an illustrative prototype? Which class of voice flow and response rule would matter?
2. **Is there an open deployment decision?** Could an accountable function still approve, reject, defer, or constrain adding a response check, and would that function consider an external technical discussion appropriate?
3. **What baseline and candidate configurations are being compared?** At a high level, is the incumbent prompt-only flow and the candidate prompt plus Jev check, or is a different model/policy change under consideration? Exact versions, thresholds, retries, timeouts, and fallback would be needed only for a later authorized intake.
4. **What requirements matter?** Which quality and false-interruption limits, reliability constraints, end-to-end/tail-latency targets, and full economic bounds govern that decision? Are they established prospectively by its owner?
5. **What evidence could be shared, if anything?** Is there an owner-approved representative evaluation path with lawful use, retention/redaction, and privacy-safe access for both InferenceLedger and a competent conventional workflow? This asks about feasibility, not for call recordings, transcripts, customer data, or private traces.

If answers do not establish a relevant decision and appropriate owner, stop before creating any intake record.

## 6. Claims to avoid

- Do not say Jev is deployed in Vapi production, that a rollout is pending, or that the prototype solves a compliance problem.
- Do not present the early detection observation as a validated recall rate, safety guarantee, or acceptable false-interruption rate.
- Do not claim InferenceLedger has external decision-value validation, production readiness, comparative superiority, or access to Vapi's internal evidence.
- Do not imply Vapi has expressed interest in collaboration, agreed to discuss Task 5, or authorized workload use.
- Do not promise savings, latency improvement, low effort, a pilot, or that protected customer material would be publicly committed.

## 7. Stop conditions

- **No relevant owner:** no function can take responsibility for a consequential bounded decision or approve an appropriate technical discussion.
- **No active decision:** the Jev example is historical or illustrative, with no currently open operational change to approve, reject, defer, or constrain.
- **No permission for evidence discussion:** even a high-level conversation about evaluation feasibility, permitted use, and privacy boundaries is inappropriate.
- **No suitable route:** the only verified path remains peer-to-peer support, or a route cannot be shown to fit this type of inquiry. Do not repurpose a sales, support, bug-report, or feature-request channel.

If any condition holds, stop progression for this candidate. A route's absence is an internal preparation blocker, not evidence that Vapi rejected a proposal.

## Validation

- [x] No Vapi contact made; no message sent, community post, or form submitted.
- [x] No outreach activity or message draft created.
- [x] No collaborator or Task-5 intake record created.
- [x] No pilot created, frozen, or executed.
- [x] No provider calls, private data, measurements, or new Task-5 evidence generated.
- [x] Task-5 project status and existing screening/decision-gap records unchanged.
