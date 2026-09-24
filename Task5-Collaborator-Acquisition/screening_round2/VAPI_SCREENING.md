# Task-5 Screening Round 2 — Vapi

**Reviewed:** 2026-09-24 UTC  
**Scope:** internal screening based on public sources  
**Candidate disposition:** `SCREENING_REQUIRED`

This disposition means only that the public technical signal merits further internal screening. It does not establish an open operational decision, an available owner, consent, willingness, or a qualified collaborator. No contact, outreach, intake, or pilot is authorized or created by this record.

## 1. Active bounded inference decision

**Publicly visible:** a bounded experiment is documented. Vapi's September 23, 2026 post describes a prototype that applies a separate Jev check to a proposed voice-assistant response before speech. The public baseline is a prompt instruction; the experimental addition is a response-level rule check. The post reports an early test catching “at least three out of four” rule-violating responses, warns that false positives can interrupt callers, and says representative evaluation is needed before active use.

**Decision status:** whether an accountable Vapi owner currently has an open approve/reject/defer decision to deploy or otherwise change an operational inference path is `NOT_SUPPLIED`. The post establishes experimentation, not an approved rollout or a still-open product decision. Do not infer that the public prototype is active in production.

**Possible bounded decision, if an owner confirms one:** for one voice flow and one response-level rule, decide whether to add Jev as a second check to the prompt-only baseline, using predeclared thresholds for violation detection, false interruption, full-path latency, cost, and reliability.

## 2. Baseline and candidate visibility

| Item | Publicly visible | Unknown / `NOT_SUPPLIED` |
| --- | --- | --- |
| Baseline | Prompt-only instruction for the selected rule. | Exact prompt, model/provider/version, call stage, traffic, and production configuration. |
| Candidate | Prompt plus a separate Jev score of the response before it is spoken; the article says the check can run alongside TTS. | Jev version, threshold, timeout/fallback behavior, rollout scope, exact invocation policy, and whether this remains under evaluation. |
| Exact change | A response-level guardrail check for a single rule is technically describable. | An owner-confirmed operational change and its decision date are not public. |

## 3. Requirements visibility

| Dimension | Public evidence | Decision requirement visibility |
| --- | --- | --- |
| Quality | An early test caught “at least three out of four” responses violating the tested rule. The post also discusses false positives and missed subtle violations. | No representative sample size, overall violation denominator, precision/recall estimate, uncertainty, segment floor, or predeclared acceptance threshold. |
| Latency | The post says Jev responds faster than speech generation and can run in parallel with TTS. | No measured end-to-end or tail-latency delta and no latency SLO/margin. |
| Cost | No per-call cost comparison is reported for this experiment. | Pricing basis, actual or estimated inference cost, TTS overlap accounting, and cost limit are `NOT_SUPPLIED`. |
| Reliability | The article identifies false interruptions and missed violations as risks. | No timeout, availability, failure, retry/fallback, interruption, or reliability-rate measurements or limits. |

## 4. Evidence availability

The [Vapi experiment post](https://vapi.ai/blog/early-experiment-with-jev) gives a public description of the prototype and a small aggregate result. It does not publish the evaluation set, item-level outcomes, sample composition, confusion matrix, evaluator controls, traces, or a frozen baseline/candidate configuration. The post explicitly says the checker is not a compliance guarantee. Public information supports screening only; it is not Task-5 pilot evidence or external validation.

## 5. Technical owner plausibility

**Plausible function:** Vapi voice-pipeline, guardrails, or applied-research engineering responsible for the prototype and any release decision. The public post attributes the experiment to Vapi technical work, so a relevant function is plausible. An operationally accountable decision owner is not publicly established; no individual is targeted here.

## 6. Public contact/community route

Vapi's [official Community page](https://vapi.ai/community) links to a general developer Discord. This verifies a public community route, not a direct route to the prototype owner or a suitable Task-5 intake channel. The route was not used.

## 7. Privacy and evidence-sharing feasibility

**Assessment:** potentially feasible only with owner approval and a carefully bounded, non-sensitive or properly sanitized workload; feasibility is not established publicly. Voice content can include personal or sensitive information, and the article discusses medical and finance examples. No workload-use permission, retention policy, redaction method, or evidence-access-parity arrangement is published.

Before any future intake, the case would need an accountable owner to approve workload provenance, consent, retention/redaction, and a privacy-preserving evidence path. Raw call content or protected traces must not be assumed shareable or placed in Git. A sanitized bundle or privately retained raw evidence with deterministic integrity references would still need to preserve decision-relevant evidence and comparable access for the conventional workflow.

## Screening gaps

- Owner confirmation that a consequential inference decision is currently open.
- Exact incumbent and candidate configurations, including model/provider versions and check policy.
- Representative evaluation population, calibrated evaluator, item-level outcomes, and false-interruption/missed-rule rates.
- Predeclared quality, latency, cost, and reliability limits.
- Workload permission, privacy/retention plan, and evidence-access parity.

## Validation

- No contact made; no message sent or form submitted.
- No outreach activity created.
- No collaborator or intake record created.
- No pilot created, frozen, or executed.
- No private evidence or new experimental evidence generated; this record summarizes public sources only.
- Task-5 project status unchanged. Cognition's existing record was not modified.
