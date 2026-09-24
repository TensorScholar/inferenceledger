# Discovery 001 — Continue

Public-source review: 2026-09-24. This is discovery only; the assessments below do not qualify a collaborator or establish a pilot instance.

## Candidate

Continue

## State

IDENTIFIED

## Discovery source

- [Continue: product overview](https://docs.continue.dev/)
- [Continue: models and roles](https://docs.continue.dev/customize/models)
- [Continue: customization and provider choice](https://docs.continue.dev/customize/overview)

## Public signal

Continue describes an open-source AI code assistant with agent, chat, edit, and autocomplete functions. Its documentation supports different model providers and distinct model roles. Those public product capabilities make a bounded model/configuration change plausible as a *type* of decision. They do not show that Continue itself owns a specific inference workload, bill, migration, or decision. The docs also describe configurations using users' provider keys.

## Possible inference-change decision

Possible decision signal: "For one owner-approved coding-assistant workflow, could a different model/provider configuration meet predeclared edit quality, reliability, latency, and economic requirements?" This is a hypothetical decision shape, not a reported Continue project.

## Known

- Continue publicly describes an AI code assistant with IDE extensions and a CLI. [Source](https://docs.continue.dev/)
- Its documentation lists multiple supported providers and configurable roles, including chat, edit, apply, autocomplete, embeddings, and reranking. [Source](https://docs.continue.dev/customize/models)
- Its customization guide says users can choose providers and models for different tasks. [Source](https://docs.continue.dev/customize/overview)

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

**Medium.** Model changes are relevant to the documented product, but its configurable, user-key model means an organization-owned operational inference decision cannot be presumed.

### Accessibility

**Medium.** Public documentation and open-source surfaces make the project visible; no decision owner, willingness to collaborate, or direct access has been established.

### Evidence feasibility

**Low.** A real, consented workload and comparable attempt, quality, latency, and economic evidence under one accountable owner are unconfirmed; user-managed configurations may fragment the evidence.

## Risks

- May be a tool for users to manage their own inference rather than the owner of the proposed inference decision.
- A public coding benchmark would not substitute for a consequential owner-approved migration.
- Cost attribution and evidence-access parity may be difficult if providers and keys belong to separate users.

## Final state

IDENTIFIED
