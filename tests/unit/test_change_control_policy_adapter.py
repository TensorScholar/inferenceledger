from __future__ import annotations

from inference_engine.application.services.change_control import (
    change_gate_policy_from_decision_contract,
)
from inference_engine.domain.change_control import (
    ChangeRequest,
    ChangeType,
    CriticalSegmentRequirement,
    DecisionContract,
    DecisionRequirements,
    InferenceSystemRef,
    WorkloadRef,
)


def test_decision_contract_maps_to_existing_change_gate_policy() -> None:
    change = ChangeRequest(
        change_id="IL-002",
        change_type=ChangeType.MODEL,
        title="Candidate model migration",
        reason="Test a cheaper candidate",
        baseline=InferenceSystemRef(
            system_id="baseline",
            provider="provider-a",
            model="model-a",
            configuration_sha256="a" * 64,
        ),
        candidate=InferenceSystemRef(
            system_id="candidate",
            provider="provider-b",
            model="model-b",
            configuration_sha256="b" * 64,
        ),
        workload=WorkloadRef(
            workload_id="workload",
            version="v1",
            sha256="c" * 64,
            item_count=50,
        ),
    )
    requirements = DecisionRequirements(
        max_mean_cost_delta_usd=-0.0001,
        max_failure_harm_rate=0.02,
        max_mean_successful_latency_delta_ms=50.0,
        max_accepted_outcome_harm_rate=0.01,
        minimum_candidate_accepted_outcome_rate=0.97,
        minimum_cost_pair_coverage=0.99,
        minimum_failure_pair_coverage=0.98,
        minimum_successful_latency_pair_coverage=0.97,
        minimum_accepted_outcome_pair_coverage=0.96,
        max_mean_provider_attempt_delta=0.1,
        max_mean_provider_retry_delta=0.05,
        minimum_operational_pair_coverage=0.95,
        critical_segments=(
            CriticalSegmentRequirement(
                tag_key="intent",
                tag_value="billing",
                minimum_tail_latency_samples=40,
                max_candidate_p95_ms=2_000,
                max_p95_regression_ms=100,
            ),
        ),
    )
    contract = DecisionContract.freeze(
        change=change,
        requirements=requirements,
        frozen_at="2026-09-28T10:00:00+02:00",
        frozen_by="decision-owner",
    )

    policy = change_gate_policy_from_decision_contract(contract)

    assert policy.max_mean_cost_delta_usd == -0.0001
    assert policy.max_failure_harm_rate == 0.02
    assert policy.max_mean_successful_latency_delta_ms == 50.0
    assert policy.max_accepted_outcome_harm_rate == 0.01
    assert policy.minimum_candidate_accepted_outcome_rate == 0.97
    assert policy.minimum_cost_pair_coverage == 0.99
    assert policy.minimum_failure_pair_coverage == 0.98
    assert policy.minimum_successful_latency_pair_coverage == 0.97
    assert policy.minimum_accepted_outcome_pair_coverage == 0.96
    assert policy.max_mean_provider_attempt_delta == 0.1
    assert policy.max_mean_provider_retry_delta == 0.05
    assert policy.minimum_operational_pair_coverage == 0.95
    assert len(policy.critical_segments) == 1
    segment = policy.critical_segments[0]
    assert segment.tag_key == "intent"
    assert segment.tag_value == "billing"
    assert segment.minimum_tail_latency_samples == 40
    assert segment.max_candidate_p95_ms == 2_000
    assert segment.max_p95_regression_ms == 100
