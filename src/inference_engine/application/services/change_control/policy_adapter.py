from __future__ import annotations

from ....benchmarking.change_gate import ChangeGatePolicy, CriticalSegmentPolicy
from ....domain.change_control.models import DecisionContract


def change_gate_policy_from_decision_contract(contract: DecisionContract) -> ChangeGatePolicy:
    """Translate the product decision contract into the established Change Gate policy.

    The domain contract intentionally does not import benchmarking implementation types. This
    application-layer adapter is the only dependency bridge required for the current gate engine.
    """

    requirements = contract.requirements
    return ChangeGatePolicy(
        max_mean_cost_delta_usd=requirements.max_mean_cost_delta_usd,
        max_failure_harm_rate=requirements.max_failure_harm_rate,
        max_mean_successful_latency_delta_ms=requirements.max_mean_successful_latency_delta_ms,
        max_accepted_outcome_harm_rate=requirements.max_accepted_outcome_harm_rate,
        minimum_cost_pair_coverage=requirements.minimum_cost_pair_coverage,
        minimum_failure_pair_coverage=requirements.minimum_failure_pair_coverage,
        minimum_successful_latency_pair_coverage=(
            requirements.minimum_successful_latency_pair_coverage
        ),
        minimum_accepted_outcome_pair_coverage=(
            requirements.minimum_accepted_outcome_pair_coverage
        ),
        confidence_level=requirements.confidence_level,
        minimum_bootstrap_iterations=requirements.minimum_bootstrap_iterations,
        max_mean_provider_attempt_delta=requirements.max_mean_provider_attempt_delta,
        max_mean_provider_retry_delta=requirements.max_mean_provider_retry_delta,
        minimum_operational_pair_coverage=requirements.minimum_operational_pair_coverage,
        critical_segments=tuple(
            CriticalSegmentPolicy(
                tag_key=segment.tag_key,
                tag_value=segment.tag_value,
                minimum_tail_latency_samples=segment.minimum_tail_latency_samples,
                max_candidate_p95_ms=segment.max_candidate_p95_ms,
                max_candidate_p99_ms=segment.max_candidate_p99_ms,
                max_p95_regression_ms=segment.max_p95_regression_ms,
                max_p99_regression_ms=segment.max_p99_regression_ms,
            )
            for segment in requirements.critical_segments
        ),
        require_tail_latency_inference=requirements.require_tail_latency_inference,
        minimum_candidate_accepted_outcome_rate=(
            requirements.minimum_candidate_accepted_outcome_rate
        ),
    )
