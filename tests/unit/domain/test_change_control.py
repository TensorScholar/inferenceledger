from __future__ import annotations

from dataclasses import replace

import pytest

from inference_engine.domain.change_control import (
    ChangeRequest,
    ChangeState,
    ChangeType,
    CriticalSegmentRequirement,
    DecisionContract,
    DecisionOutcome,
    DecisionRequirements,
    InferenceSystemRef,
    WorkloadRef,
)


def _change(
    *,
    baseline_sha: str | None = "a" * 64,
    candidate_sha: str | None = "b" * 64,
    workload_sha: str | None = "c" * 64,
) -> ChangeRequest:
    return ChangeRequest(
        change_id="IL-001",
        change_type=ChangeType.PROVIDER,
        title="Migrate support workload",
        reason="Reduce inference cost without violating hard requirements",
        baseline=InferenceSystemRef(
            system_id="baseline",
            provider="openai",
            model="baseline-model",
            configuration_sha256=baseline_sha,
        ),
        candidate=InferenceSystemRef(
            system_id="candidate",
            provider="anthropic",
            model="candidate-model",
            configuration_sha256=candidate_sha,
        ),
        workload=WorkloadRef(
            workload_id="support-prod",
            version="v1",
            sha256=workload_sha,
            item_count=100,
        ),
        evidence_sources=("litellm", "owner-approved-eval"),
    )


def _requirements() -> DecisionRequirements:
    return DecisionRequirements(
        max_mean_cost_delta_usd=0.0,
        max_failure_harm_rate=0.01,
        max_mean_successful_latency_delta_ms=100.0,
        max_accepted_outcome_harm_rate=0.01,
        minimum_candidate_accepted_outcome_rate=0.95,
        critical_segments=(
            CriticalSegmentRequirement(
                tag_key="intent",
                tag_value="billing",
                max_candidate_p95_ms=2_500,
            ),
        ),
    )


def _contract(change: ChangeRequest | None = None) -> DecisionContract:
    return DecisionContract.freeze(
        change=change or _change(),
        requirements=_requirements(),
        frozen_at="2026-09-28T10:00:00+02:00",
        frozen_by="decision-owner",
    )


def test_decision_contract_freezes_exact_change_identity() -> None:
    change = _change()
    contract = _contract(change)

    assert contract.change_id == change.change_id
    assert contract.baseline_configuration_sha256 == "a" * 64
    assert contract.candidate_configuration_sha256 == "b" * 64
    assert contract.workload_sha256 == "c" * 64
    assert len(contract.content_sha256()) == 64

    frozen = change.freeze_requirements(contract)
    assert frozen.state == ChangeState.REQUIREMENTS_FROZEN
    assert frozen.decision_contract_sha256 == contract.content_sha256()


@pytest.mark.parametrize(
    ("baseline_sha", "candidate_sha", "workload_sha", "message"),
    [
        (None, "b" * 64, "c" * 64, "baseline and candidate configuration"),
        ("a" * 64, None, "c" * 64, "baseline and candidate configuration"),
        ("a" * 64, "b" * 64, None, "workload SHA-256"),
    ],
)
def test_freeze_requires_exact_configuration_and_workload_identity(
    baseline_sha: str | None,
    candidate_sha: str | None,
    workload_sha: str | None,
    message: str,
) -> None:
    change = _change(
        baseline_sha=baseline_sha,
        candidate_sha=candidate_sha,
        workload_sha=workload_sha,
    )

    with pytest.raises(ValueError, match=message):
        DecisionContract.freeze(
            change=change,
            requirements=_requirements(),
            frozen_at="2026-09-28T10:00:00+02:00",
            frozen_by="decision-owner",
        )


def test_change_lifecycle_is_explicit_and_fail_closed() -> None:
    change = _change()
    contract = _contract(change)

    frozen = change.freeze_requirements(contract)
    collecting = frozen.start_evidence_collection()
    ready = collecting.mark_ready_for_decision()
    approved = ready.record_decision(DecisionOutcome.APPROVE)
    deployed = approved.mark_deployed()
    invalidated = deployed.invalidate("candidate model version changed")

    assert collecting.state == ChangeState.EVIDENCE_COLLECTING
    assert ready.state == ChangeState.READY_FOR_DECISION
    assert approved.state == ChangeState.APPROVED
    assert deployed.state == ChangeState.DEPLOYED
    assert invalidated.state == ChangeState.INVALIDATED
    assert invalidated.invalidated_reason == "candidate model version changed"


@pytest.mark.parametrize(
    ("outcome", "expected_state"),
    [
        (DecisionOutcome.APPROVE, ChangeState.APPROVED),
        (DecisionOutcome.REJECT, ChangeState.REJECTED),
        (DecisionOutcome.ABSTAIN, ChangeState.ABSTAINED),
    ],
)
def test_decision_outcomes_have_distinct_terminal_states(
    outcome: DecisionOutcome,
    expected_state: ChangeState,
) -> None:
    ready = (
        _change()
        .freeze_requirements(_contract())
        .start_evidence_collection()
        .mark_ready_for_decision()
    )

    assert ready.record_decision(outcome).state == expected_state


def test_invalid_lifecycle_transition_is_rejected() -> None:
    with pytest.raises(ValueError, match="invalid change transition"):
        _change().start_evidence_collection()


def test_contract_identity_mismatch_is_rejected() -> None:
    change = _change()
    contract = replace(_contract(change), candidate_system_id="different-candidate")

    with pytest.raises(ValueError, match="candidate identity"):
        change.freeze_requirements(contract)


def test_requirement_bounds_and_duplicate_segments_are_rejected() -> None:
    with pytest.raises(ValueError, match="minimum_candidate_accepted_outcome_rate"):
        replace(_requirements(), minimum_candidate_accepted_outcome_rate=1.1)

    duplicate = CriticalSegmentRequirement(tag_key="intent", tag_value="billing")
    with pytest.raises(ValueError, match="critical_segments"):
        replace(_requirements(), critical_segments=(duplicate, duplicate))


def test_freeze_timestamp_must_be_timezone_aware() -> None:
    with pytest.raises(ValueError, match="timezone"):
        DecisionContract.freeze(
            change=_change(),
            requirements=_requirements(),
            frozen_at="2026-09-28T10:00:00",
            frozen_by="decision-owner",
        )


def test_requirements_revision_is_versioned_before_evidence_collection() -> None:
    change = _change()
    first = _contract(change)
    frozen = change.freeze_requirements(first)
    revised_requirements = replace(
        _requirements(),
        minimum_candidate_accepted_outcome_rate=0.96,
    )
    second = DecisionContract.revise(
        previous=first,
        change=frozen,
        requirements=revised_requirements,
        frozen_at="2026-09-28T11:00:00+02:00",
        frozen_by="decision-owner",
    )
    revised_change = frozen.replace_frozen_requirements(
        previous=first,
        replacement=second,
    )

    assert second.revision == 2
    assert second.content_sha256() != first.content_sha256()
    assert revised_change.decision_contract_sha256 == second.content_sha256()


def test_requirements_cannot_be_revised_after_evidence_collection_starts() -> None:
    change = _change()
    first = _contract(change)
    collecting = change.freeze_requirements(first).start_evidence_collection()

    with pytest.raises(ValueError, match="REQUIREMENTS_FROZEN"):
        DecisionContract.revise(
            previous=first,
            change=collecting,
            requirements=_requirements(),
            frozen_at="2026-09-28T11:00:00+02:00",
            frozen_by="decision-owner",
        )
