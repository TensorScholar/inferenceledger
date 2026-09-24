# Task-5 candidate discovery — round 2 summary

**Reviewed:** 2026-09-24 UTC  
**Repository:** `TensorScholar/inferenceledger`

## Result

Vapi is the strongest new prospect for internal screening. Its Sep 23 public post describes an in-progress, bounded response-check experiment in a real-time voice pipeline and states that further experiments are needed. Pipecat/Daily is the next screening priority: it publishes recent model comparisons with task quality, latency, and estimated cost and has an open developer community, but no actual adoption decision is public.

OpenHands has especially strong benchmark evidence and an explicit research/community channel, but the current signal is an ongoing model-selection benchmark rather than a clearly owned operational migration. Cedana has a well-bounded warm-replica versus checkpoint-restore tradeoff with measurements, but the actual deployment decision and an appropriate technical contact route are unknown. Retell is rejected for this round because its public article describes an existing fallback design without a measured candidate comparison or an open decision.

## Overall internal priority

Ranked primarily by decision clarity, with evidence availability and contact accessibility as tie-breakers. Scores are qualitative 1–5 ratings, not qualification or validation.

| Rank | Candidate | Decision clarity | Evidence availability | Contact accessibility | Recommendation |
| --- | --- | ---: | ---: | ---: | --- |
| 1 | Vapi | 5 | 4 | 4 | `SCREENING_REQUIRED` |
| 2 | Pipecat / Daily | 4 | 4 | 5 | `SCREENING_REQUIRED` |
| 3 | Cedana | 4 | 4 | 2 | `IDENTIFIED` |
| 4 | OpenHands | 3 | 5 | 5 | `IDENTIFIED` |
| 5 | Retell AI | 2 | 2 | 4 | `REJECT` |

## Ranking by each criterion

**Decision clarity:** Vapi; Pipecat and Cedana (tie); OpenHands; Retell.  
**Evidence availability:** OpenHands; Vapi, Pipecat, and Cedana (tie); Retell.  
**Contact accessibility:** Pipecat and OpenHands (tie); Vapi and Retell (tie); Cedana.

## Screening boundaries

- `SCREENING_REQUIRED` is an internal recommendation only. It does not authorize contact and does not mean the candidate has an open decision, an available owner, or willingness to participate.
- Vapi screening must establish the guardrail prototype's current owner, representative evaluation set, missed-rule and false-interruption rates, end-to-end latency, cost, and sensitive-use boundary.
- Pipecat screening must establish whether a specific prospective PhoneLLM-versus-incumbent deployment or recommendation decision exists, along with workload relevance, evaluation controls, and actual versus modeled inference costs.
- Do not treat OpenHands benchmark interests or Cedana's published architecture analysis as an active owner migration without a new public signal.

## Validation

- [x] No one contacted; no message sent and no form submitted.
- [x] No outreach activity, forum post, GitHub issue/comment, or community message created.
- [x] No collaborator or intake record created; no pilot created, frozen, or executed.
- [x] No calls, experiments, or new Task-5 decision evidence generated. These files summarize cited public sources only.
- [x] Task-5 status unchanged: preparation `STARTED`; concrete pilot `NOT FROZEN`; execution readiness `BLOCKED — EXTERNAL FACTS REQUIRED`; execution `NOT STARTED`; external decision-value evidence `NOT_STARTED`.
