# Commercial Product Thesis

Status date: 2026-09-28  
Status: **FROZEN PRODUCT HYPOTHESIS / NOT COMMERCIALLY VALIDATED**

## 1. Product thesis

InferenceLedger is the decision layer for consequential inference changes.

The first commercial wedge is **LLM model and provider migration assurance**:

> Before a team changes a production model, provider, or inference policy, InferenceLedger determines whether the change satisfies predeclared quality, reliability, latency, and economic requirements, identifies evidence that is missing or insufficient, and preserves a reconstructable decision record.

The intended product outcome is not another score or dashboard. It is one explicit decision:

- **APPROVE** — the predeclared requirements are supported by sufficient evidence;
- **REJECT** — one or more non-compensatory requirements are violated;
- **ABSTAIN** — the available evidence is insufficient to support approval or rejection.

This is a commercial hypothesis to validate. It is not evidence of product-market fit, willingness-to-pay, customer validation, or production readiness.

## 2. Problem statement

Teams already have access to model evaluations, traces, provider telemetry, cost estimates, billing exports, and CI regression tools. The remaining operational problem is that those surfaces are often separate and do not by themselves establish whether a specific production inference change should ship.

The decision owner needs to be able to answer:

- What exact baseline and candidate are being compared?
- What workload and critical segments does the claim apply to?
- Which requirements were frozen before results were visible?
- Did quality, reliability, latency, and economics all satisfy the required bounds?
- Were retries, fallbacks, failures, and unknown costs represented honestly?
- Which evidence was observed, reconstructed, externally reported, estimated, unavailable, or unknown?
- Can the decision be reproduced and challenged later?
- What future change would invalidate the approval?

InferenceLedger is built around that decision boundary.

## 3. Category and commercial wedge

**Category:** inference-change assurance.

**Initial commercial wedge:** model/provider migration assurance.

Initial examples:

- current model -> cheaper candidate model;
- provider A -> provider B;
- hosted provider -> another hosting surface;
- direct provider -> gateway-mediated execution;
- bounded retry/fallback/routing-policy changes where the current evidence model can represent the change honestly.

The product must not broaden beyond the evidence it can defend.

## 4. Initial ICP

The initial ideal customer is an AI-native startup or scale-up with:

- at least one production LLM workload;
- recurring model/provider changes or material pressure to make one;
- meaningful inference spend, reliability exposure, or migration risk;
- an accountable technical decision owner;
- a workload that can be evaluated under prospectively defined requirements.

Primary user roles:

- AI platform / ML platform engineer;
- staff or principal AI engineer;
- inference/platform lead.

Likely economic buyers:

- CTO;
- Head of AI;
- Head of AI/ML Platform;
- infrastructure/platform leadership.

Role title is not sufficient. The buyer must own or materially care about a consequential inference-change decision.

## 5. Buying triggers

The strongest initial buying triggers are:

- provider or model retirement;
- a materially cheaper candidate model;
- a new model release that could replace the incumbent;
- provider contract or pricing change;
- latency or reliability pressure;
- a planned provider migration;
- a retry/fallback/routing-policy change with material quality or economic consequences.

InferenceLedger should sell against an active decision, not a generic desire for "better AI tooling."

## 6. Market reality and differentiation boundary

The product must not claim ordinary evaluation, experiment comparison, or CI regression gating as unique.

As of this status date:

- Braintrust publicly supports experiment comparison, cost tracking, and CI gates that can block merges on quality regressions.
- EvalShift is explicitly positioned around LLM migration testing, baseline/candidate comparison, paired analysis, cost/latency comparison, and PR gating.
- Arize Phoenix supports tracing, evaluation, datasets, and experiments for testing changes with evidence.
- Giskard supports evaluation across development/deployment/production workflows, including CI/CD non-regression testing.

Therefore the differentiated claim must be narrower:

> InferenceLedger turns a consequential inference change into a preregistered, multi-dimensional, evidence-bounded engineering decision whose provenance, uncertainty, and remaining unknowns can be reconstructed.

Differentiation targets:

1. **Change-centric contract** rather than experiment-centric product identity.
2. **Predeclared decision requirements** before claim-bearing results are visible.
3. **Non-compensatory decision semantics** across quality, reliability, latency, economics, and critical segments.
4. **Attempt-chain economics** that do not erase retries, fallbacks, failures, or unknown cost.
5. **Evidence provenance and completeness** rather than a score without a trust boundary.
6. **Explicit ABSTAIN semantics** when evidence cannot support a decision.
7. **Reconstructable decision bundles** that can later be audited and, in a future phase, invalidated/revalidated.

Market references used for this dated positioning check:

- Braintrust CI/CD: https://www.braintrust.dev/learn/ci-cd/v0
- EvalShift: https://www.evalshift.dev/
- Arize Phoenix: https://arize.com/phoenix/
- Giskard evaluations: https://docs.giskard.ai/hub/ui/evaluations

These references establish adjacent capability, not competitive inferiority/superiority.

## 7. Product workflow

The intended commercial workflow is:

```text
ChangeRequest
    |
    v
DecisionContract
    |
    v
Evidence acquisition/import
    |
    v
Paired + segmented comparison
    |
    v
Non-compensatory Change Gate
    |
    v
APPROVE / REJECT / ABSTAIN
    |
    v
Reconstructable decision bundle
```

The current pilot-authoritative path remains valid evidence infrastructure. Commercialization must wrap and reuse it rather than fork its semantics.

## 8. Commercial value mechanism

InferenceLedger creates value only when it improves a real decision. Potential value mechanisms include:

- reducing engineering time spent assembling migration evidence;
- reducing the risk of shipping a cheaper/faster candidate that violates a hard quality or reliability constraint;
- enabling a defensible migration that would otherwise be delayed because evidence is fragmented;
- exposing retry/fallback or incomplete-cost effects that invalidate naive savings claims;
- preserving the reason and evidence behind a production change.

No fixed ROI, savings percentage, or deployment-safety claim is allowed without case-specific evidence.

## 9. Non-goals

The first commercial product is not:

- a generic LLM gateway;
- a general-purpose router;
- a prompt CMS;
- a generic observability platform;
- a generic evaluation platform;
- a provider leaderboard;
- a universal billing or FinOps platform;
- an agent framework;
- a broad dashboard suite.

External tools may be evidence sources. InferenceLedger should complement them where possible instead of rebuilding their mature surface area.

## 10. Commercial validation target

The first meaningful commercial milestone is:

> A real external team uses InferenceLedger on one consequential model/provider change, the evidence changes or materially supports the engineering decision, and the team pays for the assessment or continued use.

Before that event:

- commercial validation remains **NOT_STARTED**;
- pricing remains a hypothesis;
- no product-market-fit claim is admissible.

GitHub stars, number of integrations, test count, and feature count are not substitutes for this milestone.

## 11. Engineering implications

Near-term engineering should prioritize only capabilities that strengthen the commercial decision workflow:

1. introduce a canonical `ChangeRequest` domain contract;
2. introduce a frozen, versioned `DecisionContract`;
3. map that contract onto the existing Change Gate without duplicating gate semantics;
4. preserve the existing pilot evidence and historical-artifact boundaries;
5. later add decision-report, CI/GitHub, and revalidation surfaces only after the core change contract is stable.

A feature is not justified merely because it is technically interesting.
