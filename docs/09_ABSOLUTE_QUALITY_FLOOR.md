# Absolute candidate-quality floor

**Status:** engineering decision-safety repair (Mission 5.1).  
**Does not change:** Mission 4 or Mission 5 recorded decisions, measured results, or pre-registered policies.

This note records a product-level gap that Mission 5 made visible, and the contract added for future Change Gate decisions. It is not a rerun of IFStruct and invents no retroactive quality threshold for the historical experiment.

## Mission 5 retrospective

**FACT:** Mission 5 candidate IFStruct accepted-outcome rate = 0/100.

**FACT:** historical relative accepted-outcome harm check passed because there were zero baseline-good -> candidate-bad transitions.

**FACT:** historical final decision remained `INCONCLUSIVE` because cost evidence was inconclusive.

**FACT:** historical policy lacked an absolute candidate-quality threshold.

**INFERENCE:** this revealed an unsafe potential future SHIP path if all other checks were to pass under a similarly floorless policy.

The stored Mission 5 decision remains `INCONCLUSIVE`. A later floor was not present in its pre-registration and is not written back into its artifacts.

## Future contract

SHIP requires both:

1. relative accepted-outcome non-regression / harm check; and
2. an explicit pre-registered absolute candidate accepted-outcome floor, with exact binomial evidence.

The policy field is `minimum_candidate_accepted_outcome_rate`, a value in `[0, 1]`. It is not inferred from results. It is not a universal product default. Workloads may pre-register different floors. Cost or latency improvement cannot compensate for floor failure.

Historical policies that omit the field remain readable. Evaluating a new decision with a missing floor is `INCONCLUSIVE` (fail closed). An explicit `0.0` is a legal pre-registered value and is not a silent default.

## Statistical method

When pass and trial counts are available, the gate uses the one-sided exact Clopper-Pearson lower bound implemented as the complement of `exact_binomial_upper_confidence_bound` on the complementary failure count. Zero-variance binary quality does not use bootstrap or Wald intervals.

- missing floor or missing/invalid candidate quality counts -> `INCONCLUSIVE`
- observed candidate rate below the configured floor -> `FAIL` / `NO_GO`
- observed rate meets the floor but the exact lower bound does not -> `REVIEW`
- exact lower bound meets the floor, with required coverage -> `PASS`

Critical segments inherit the same global floor. They do not receive independently invented per-segment thresholds.
