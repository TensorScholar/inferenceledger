# Vapi final contact gate review

**Internal review only — 2026-09-25 (UTC)**  
**Candidate state:** `ADVANCE_TO_CONTACT_PREPARATION` (internal decision-gap recommendation). The existing Vapi screening record remains `SCREENING_REQUIRED`; this review does not change either record or Task-5 status.

## 1. Candidate status summary

Vapi reached this gate because its [public Jev experiment](https://vapi.ai/blog/early-experiment-with-jev) describes a bounded, technically relevant comparison: prompt-level instructions versus an additional response check before a voice assistant speaks. The experiment exposes a plausible tradeoff among rule-following quality, false positives, and the latency and cost of an additional inference step. The [decision-gap analysis](../decision_gap_analysis/VAPI_DECISION_GAPS.md) allowed internal contact preparation, and the [contact preparation plan](VAPI_CONTACT_PREPARATION.md) scoped any eventual conversation to a technical exploration.

The public account describes an early experiment. It does not establish a current, owner-backed deployment choice, production use, a defined incumbent and candidate for a live decision, an evaluation dataset, quantitative acceptance thresholds, permission to share results, or willingness to discuss the work externally. A public developer community exists, but a suitable route to the accountable technical function has not been verified.

## 2. Contact authorization assessment

| Gate question | Assessment | Implication |
| --- | --- | --- |
| Verified route to an appropriate technical function? | **No.** The official [community route](https://vapi.ai/community) leads to a developer Discord. The [support guidance](https://docs.vapi.ai/support) describes it as peer-to-peer help; its customer support routes are tier-dependent. Neither source verifies that an external research inquiry reaches the relevant engineering owner. | Blocks preparation of a directed first-contact draft through a presumed owner route. |
| Evidence of an active decision? | **Not established.** The Jev post documents an early experiment, not an announced open deployment or evaluation decision. | Do not describe Vapi as seeking a replacement, running a current selection, or inviting outside work. |
| Identifiable owner function? | **Plausible, unverified:** engineering responsible for the voice pipeline, guardrails, or inference architecture. No accountable team or individual has been confirmed as the recipient for this inquiry. | A function can guide further public research; it is not a contact identity or permission. |
| First conversation objective sufficiently bounded? | **Yes, conditionally.** The existing plan limits it to asking whether this class of response-check tradeoff is relevant now and whether an external technical discussion is appropriate. | A bounded objective does not cure the missing route or authorize a message. |

## 3. Route assessment

*Classification concerns suitability for a future technical inquiry; a verified URL alone does not verify delivery to a decision owner.*

| Public route or route class | Classification | Assessment |
| --- | --- | --- |
| [Vapi community](https://vapi.ai/community) / developer Discord | **Partially suitable** | Verified public community and potential venue for peer technical discussion. No verified channel to the responsible guardrail or inference decision function; posting there would be external activity and is not authorized by this review. |
| [Vapi support guidance](https://docs.vapi.ai/support): tier-dependent customer support email or Slack | **Unsuitable** | The documented routes serve eligible customer support tiers. No entitlement or suitability for unsolicited external research is established. |
| Product feedback, sales, or demo routes | **Unsuitable** | Their stated functions do not establish a route for a focused technical conversation with an accountable owner. |

No individual contact is identified or inferred. **No verified route to the appropriate technical function is available at this gate.**

## 4. Decision

**HOLD_PENDING_MORE_INFORMATION**

The public experiment supports a narrowly framed technical question, and the exploratory objective is sufficiently bounded. The known public route, however, is a peer community rather than a verified route to the relevant function. The experiment also does not establish a live decision. Preparing a first-contact draft addressed to an assumed owner or relying on the community as an owner channel would go beyond the verified facts. Reopen this draft gate only if current public information verifies a suitable technical function and an appropriate public route for an exploratory inquiry; re-review the factual wording before drafting. This decision does not authorize sending anything.

## 5. Remaining blockers and unknowns

| Area | Missing fact | Gate relevance |
| --- | --- | --- |
| Owner | Which function actually owns any response-check or voice-pipeline inference choice, and whether it accepts outside technical discussion. | No verified appropriate recipient for a directed draft. |
| Active decision | Whether Jev evaluation continues and whether there is a present, bounded deployment or alternative-selection decision. | Do not assume an open problem. A truthful exploratory question could establish this in a permitted future conversation. |
| Requirements | Relevant quality or rule adherence, added response latency, cost, reliability, and false-positive limits; current acceptance criteria. | Needed to evaluate a possible Task-5 intake, not to claim readiness now. |
| Evidence permissions | Whether an owner may share comparative configurations, measurements, or suitably summarized evaluation results, and under which terms. | No evidence is available for or generated by this review. |
| Privacy boundaries | What data may be discussed or shared, including user audio/transcripts, prompts, policy rules, and derived metrics; any required aggregation or redaction. | Must be resolved before any evidence discussion or Task-5 intake. Do not request private data. |
| Contact route | A current, public, appropriate path to the technical function; community participation alone is not confirmation of owner access. | **Immediate blocker** to preparing a directed first-contact draft. |

Finding a route would leave the active-decision, requirements, evidence-permission, and privacy questions unanswered. In particular, internal permission to draft would neither qualify Vapi for Task-5 nor authorize contact or intake.

## 6. Safety boundary and validation

- No Vapi contact occurred; no message, form, or community post was sent.
- No outreach activity or first-contact draft was created.
- No collaborator, intake, or pilot was created.
- No Task-5 evidence was generated or requested; no inference calls were made for this review.
- Task-5 status and the existing screening, decision-gap, and contact-preparation records remain unchanged.
