# Task-5 Screening Round 2 — Pipecat / Daily

**Reviewed:** 2026-09-24 UTC  
**Scope:** internal screening based on public sources  
**Candidate disposition:** `SCREENING_REQUIRED`

This disposition means only that the public technical signal merits further internal screening. It does not establish an open operational decision, an available owner, consent, willingness, or a qualified collaborator. No contact, outreach, intake, or pilot is authorized or created by this record.

## 1. Active bounded inference decision

**Publicly visible:** Daily/Pipecat has published PhoneBench Alpha 1 and released PhoneLLM Alpha 1, with public evidence of ongoing open-weight model training for low-latency, multi-turn agent workloads. The benchmark compares PhoneLLM to named model alternatives on phone-assistant dialogue and tool calling.

**Decision status:** no public source reviewed establishes that Pipecat/Daily, or an accountable external workload owner, currently has an open operational decision to adopt PhoneLLM instead of a named incumbent. The benchmark is evidence of a model comparison; it does not establish a live migration, serving-default, or customer deployment decision. That decision and its owner are `NOT_SUPPLIED`.

**Possible bounded decision, if an owner confirms one:** for one identified phone-agent workload and fixed serving configuration, decide whether PhoneLLM Alpha 1 should replace a named incumbent under predeclared task-quality, tool-correctness, latency, cost, and reliability requirements. The benchmark alone does not supply that workload or operational decision.

## 2. Baseline and candidate visibility

| Item | Publicly visible | Unknown / `NOT_SUPPLIED` |
| --- | --- | --- |
| Benchmark comparator | GPT-5.6 Terra is a named PhoneBench row; its published score, latency, and estimated cost can be compared with PhoneLLM Alpha 1. | Whether GPT-5.6 Terra is an incumbent for any live workload, and whether the benchmark pair maps to an owner's decision. |
| Benchmark candidate | PhoneLLM 30B Alpha 1 is a named model row and an open-weight fine-tune based on NVIDIA Nemotron 3 Nano. | Production serving configuration, provider/hardware identity for the intended workload, and whether it is a candidate in an open migration. |
| Exact change | A model-level PhoneLLM-versus-GPT-5.6 Terra comparison is visible in the benchmark. | Owner-confirmed baseline/candidate pair, full pipeline configuration, workload, rollout, retries/fallbacks, and operational action. |

## 3. Requirements visibility

| Dimension | Public evidence | Decision requirement visibility |
| --- | --- | --- |
| Quality | PhoneBench reports an aggregate score of 72.3% for PhoneLLM versus 72.4% for GPT-5.6 Terra. The site says its judge panel is calibrated against human labels and describes several quality dimensions. | No workload-owner acceptance threshold, critical-segment floor, uncertainty interval, or decision margin is published. The full harness and methodology are not yet published. |
| Latency | Published P95 time-to-first-answer-token is approximately 600 ms for PhoneLLM versus 1,957 ms for GPT-5.6 Terra. | No owner-specific SLO or full voice-pipeline/end-to-end tail-latency requirement is published. The reported endpoint is first answer token. |
| Cost | The table estimates $0.0025/minute for PhoneLLM and $0.0347/minute for GPT-5.6 Terra. The page explains that hosted costs use API list prices and self-hosted costs use modeled GPU serving costs. | These are benchmark estimates, not actual workload bills. The applicable accounting basis, all-in cost, currency policy, and owner-approved cost limit are `NOT_SUPPLIED`. The page's “roughly 94%” headline differs slightly from the reduction implied by the rounded table values. |
| Reliability | The benchmark evaluates tool calling and dialogue quality. | No reliability/failure rate, timeouts, retries, fallback behavior, availability target, or corresponding threshold is reported. |

## 4. Evidence availability

The [PhoneBench Alpha 1 page](https://www.pipecat.ai/benchmarks/phonebench-alpha-1) provides an aggregate model table and describes its judge panel, latency endpoint, and cost-estimation basis. It says the full harness and methodology will be published as PhoneBench matures. The [PhoneLLM Alpha 1 model card](https://huggingface.co/pipecat-ai/phonellm-alpha-1) makes model details and weights publicly inspectable. Public benchmark rows are available; the underlying workload rows, reference responses, individual judge outputs, serving traces, actual provider billing, and a live owner's decision evidence are not established by those pages.

## 5. Technical owner plausibility

**Plausible function:** the Pipecat/Daily model-training or benchmark engineering function is plausibly responsible for PhoneLLM and PhoneBench. A separate accountable owner for an operational deployment or migration decision is not publicly identified. The team function is plausible; ownership of the specific Task-5 decision is unverified.

## 6. Public contact/community route

Public technical routes include the [Pipecat GitHub repository](https://github.com/pipecat-ai/pipecat), which exposes project issues and pull requests, and the [Pipecat Discord community](https://discord.gg/pipecat), linked from the official benchmark page. These are public project/community routes, not verified paths to an accountable inference-decision owner or a Task-5 intake. Neither route was used.

## 7. Privacy and evidence-sharing feasibility

**Assessment:** public benchmark material and open model weights are inspectable, but feasibility of sharing decision-grade workload evidence is unverified. The benchmark does not establish that its underlying tasks, labels, or traces can be shared, nor does it supply a workload owner's consent, retention policy, or evidence-access-parity plan.

An external case could be considered only if a decision owner approved a decision-relevant workload and an evidence policy that protects raw/private content while preserving provenance, integrity, and equivalent evidence access for the conventional comparator. No such approval or workload is public. Public benchmark results alone do not substitute for an external workload or owner-approved evidence.

## Screening gaps

- A specific, currently open adoption/migration decision and accountable owner.
- The actual workload and incumbent/candidate serving configurations.
- Predeclared quality, latency, cost, and reliability thresholds.
- Full benchmark methodology or an owner-approved, calibrated evaluation plan.
- Actual versus estimated cost basis and invocation-level reliability evidence.
- Workload permission, privacy/retention terms, and evidence-access parity.

## Validation

- No contact made; no message sent or form submitted.
- No outreach activity created.
- No collaborator or intake record created.
- No pilot created, frozen, or executed.
- No private evidence or new experimental evidence generated; this record summarizes public sources only.
- Task-5 project status unchanged. Cognition's existing record was not modified.
