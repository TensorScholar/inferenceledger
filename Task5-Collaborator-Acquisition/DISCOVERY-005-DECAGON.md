# Discovery 005 — Decagon

Public-source review: 2026-09-24. This is discovery only; the assessments below do not qualify a collaborator or establish a pilot instance.

## Candidate

Decagon

## State

IDENTIFIED

## Discovery source

- [Decagon: conversational AI product](https://decagon.ai/product/overview)
- [Decagon: model evaluation loop](https://decagon.ai/blog/evaluation-engine-ai-agents)
- [Decagon: research and model platform](https://decagon.ai/blog/introducing-decagon-labs)

## Public signal

Decagon describes a customer-facing AI agent product using a mix of external and its own models. Its technical writing discusses offline evaluation and online A/B testing of model/system components. These public facts make consequential inference configuration decisions plausible, without identifying a current migration, workload, or external collaboration interest.

## Possible inference-change decision

Possible decision signal: "For a defined, owner-approved customer-support workflow, could a changed model or execution configuration preserve predeclared quality, reliability, latency, and economics?" This is a hypothetical study shape only.

## Known

- Decagon describes AI agents for customer conversations, with testing, versioning, A/B experiments, and traceability from model calls. [Source](https://decagon.ai/product/overview)
- Its engineering article says the product uses models from multiple outside providers alongside fine-tuned models and describes offline evaluation followed by online A/B testing. [Source](https://decagon.ai/blog/evaluation-engine-ai-agents)
- Its research article describes its own training, evaluation, and inference platforms. [Source](https://decagon.ai/blog/introducing-decagon-labs)

## Unknown

- Workload: **NOT_SUPPLIED**
- Baseline model: **NOT_SUPPLIED**
- Candidate model: **NOT_SUPPLIED**
- Requirements: **NOT_SUPPLIED**
- Evaluation criteria: **NOT_SUPPLIED**
- Decision owner: **NOT_SUPPLIED**
- Privacy constraints: **NOT_SUPPLIED**
- Evidence availability: **NOT_SUPPLIED**

## Fit assessment

### Problem fit

**High.** Customer-facing agent inference and publicly described model evaluation align with bounded operational changes. A real, independent decision has not been supplied.

### Accessibility

**Low.** The enterprise product and proprietary research stack imply a high coordination burden for a first external study; this is an assessment, not a claim of unwillingness.

### Evidence feasibility

**Low.** Public traceability and evaluation claims do not show that representative customer conversations, raw attempt/cost evidence, calibrated independent adjudication, or comparator parity would be available to an outside pilot.

## Risks

- Customer-conversation privacy and contractual constraints may prevent admissible evidence access.
- The existing evaluation and A/B infrastructure may make a strong comparator and incremental study value difficult to establish.
- Proprietary models and internal economics may be difficult to compare on a common accounting basis.

## Final state

IDENTIFIED
