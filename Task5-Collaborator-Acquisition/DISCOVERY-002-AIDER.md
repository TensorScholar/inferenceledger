# Discovery 002 — Aider

Public-source review: 2026-09-24. This is discovery only; the assessments below do not qualify a collaborator or establish a pilot instance.

## Candidate

Aider

## State

IDENTIFIED

## Discovery source

- [Aider: installation and product description](https://aider.chat/docs/install.html)
- [Aider: connecting to LLMs](https://aider.chat/docs/llms.html)
- [Aider: models and API keys](https://aider.chat/docs/troubleshooting/models-and-keys.html)
- [Aider's public repository](https://github.com/Aider-AI/aider)

## Public signal

Aider presents itself as AI pair programming in the terminal. It supports several LLM providers and local models; its setup lets users choose a model and supply API keys. This makes model choice relevant to the tool's behavior, but the public sources do not establish an Aider-owned hosted inference workload or a company-level migration decision. Its published model leaderboards are not, by themselves, an eligible Task-5 use case.

## Possible inference-change decision

Possible decision signal: "If an accountable Aider operator owns a real coding workflow, could changing its configured model/provider preserve task quality and reliability within predeclared latency and cost limits?" This is hypothetical and does not identify such an operator or workload.

## Known

- Aider describes its product as terminal-based AI pair programming and provides a public GitHub repository. [Source](https://aider.chat/docs/install.html)
- Its documentation lists multiple remote and local LLM connection options. [Source](https://aider.chat/docs/llms.html)
- Its model setup accepts user-provided model choices and API keys. [Source](https://aider.chat/docs/troubleshooting/models-and-keys.html)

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

**Low.** The documented product has meaningful model choice, but is an installable developer tool rather than an evidenced AI-native SaaS operator with a centrally owned inference migration.

### Accessibility

**Medium.** The project has a public repository and documentation; no identified decision owner or collaboration interest is known.

### Evidence feasibility

**Low.** User-selected providers and keys do not establish access to an owner-approved workload, provider-attempt traces, accounting, or a conventional comparator. A leaderboard-only study would miss the required decision.

## Risks

- May be a tool provider rather than the owner of a bounded inference change.
- Public model leaderboards could divert the work into generic benchmark comparison.
- A synthetic coding task could appear feasible while failing to represent an accountable operational decision.

## Final state

IDENTIFIED
