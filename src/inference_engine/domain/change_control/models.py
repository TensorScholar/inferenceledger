from __future__ import annotations

import json
from dataclasses import asdict, dataclass, replace
from datetime import datetime
from enum import StrEnum
from hashlib import sha256
from math import isfinite

CHANGE_REQUEST_VERSION = "change-request-v1"
DECISION_CONTRACT_VERSION = "decision-contract-v1"


class ChangeType(StrEnum):
    MODEL = "model"
    PROVIDER = "provider"
    EXECUTION_POLICY = "execution_policy"


class ChangeState(StrEnum):
    DRAFT = "draft"
    REQUIREMENTS_FROZEN = "requirements_frozen"
    EVIDENCE_COLLECTING = "evidence_collecting"
    READY_FOR_DECISION = "ready_for_decision"
    APPROVED = "approved"
    REJECTED = "rejected"
    ABSTAINED = "abstained"
    DEPLOYED = "deployed"
    INVALIDATED = "invalidated"


class DecisionOutcome(StrEnum):
    APPROVE = "approve"
    REJECT = "reject"
    ABSTAIN = "abstain"


@dataclass(frozen=True)
class InferenceSystemRef:
    system_id: str
    provider: str
    model: str
    configuration_sha256: str | None = None

    def __post_init__(self) -> None:
        for field_name in ("system_id", "provider", "model"):
            value = getattr(self, field_name).strip()
            if not value:
                raise ValueError(f"{field_name} must be non-empty")
            object.__setattr__(self, field_name, value)
        if self.configuration_sha256 is not None:
            object.__setattr__(
                self,
                "configuration_sha256",
                _validated_sha256(self.configuration_sha256, "configuration_sha256"),
            )


@dataclass(frozen=True)
class WorkloadRef:
    workload_id: str
    version: str
    sha256: str | None = None
    item_count: int | None = None

    def __post_init__(self) -> None:
        for field_name in ("workload_id", "version"):
            value = getattr(self, field_name).strip()
            if not value:
                raise ValueError(f"{field_name} must be non-empty")
            object.__setattr__(self, field_name, value)
        if self.sha256 is not None:
            object.__setattr__(
                self,
                "sha256",
                _validated_sha256(self.sha256, "workload sha256"),
            )
        if self.item_count is not None and (
            isinstance(self.item_count, bool) or self.item_count < 1
        ):
            raise ValueError("item_count must be positive when present")


@dataclass(frozen=True)
class CriticalSegmentRequirement:
    tag_key: str
    tag_value: str
    minimum_tail_latency_samples: int = 30
    max_candidate_p95_ms: int | None = None
    max_candidate_p99_ms: int | None = None
    max_p95_regression_ms: int | None = None
    max_p99_regression_ms: int | None = None

    def __post_init__(self) -> None:
        for field_name in ("tag_key", "tag_value"):
            value = getattr(self, field_name).strip()
            if not value:
                raise ValueError(f"{field_name} must be non-empty")
            object.__setattr__(self, field_name, value)
        if (
            isinstance(self.minimum_tail_latency_samples, bool)
            or self.minimum_tail_latency_samples < 1
        ):
            raise ValueError("minimum_tail_latency_samples must be positive")
        for field_name in (
            "max_candidate_p95_ms",
            "max_candidate_p99_ms",
            "max_p95_regression_ms",
            "max_p99_regression_ms",
        ):
            value = getattr(self, field_name)
            if value is not None and (isinstance(value, bool) or value < 0):
                raise ValueError(f"{field_name} must be non-negative")


@dataclass(frozen=True)
class DecisionRequirements:
    max_mean_cost_delta_usd: float
    max_failure_harm_rate: float
    max_mean_successful_latency_delta_ms: float
    max_accepted_outcome_harm_rate: float
    minimum_candidate_accepted_outcome_rate: float
    minimum_cost_pair_coverage: float = 1.0
    minimum_failure_pair_coverage: float = 1.0
    minimum_successful_latency_pair_coverage: float = 1.0
    minimum_accepted_outcome_pair_coverage: float = 1.0
    confidence_level: float = 0.95
    minimum_bootstrap_iterations: int = 10_000
    max_mean_provider_attempt_delta: float | None = None
    max_mean_provider_retry_delta: float | None = None
    minimum_operational_pair_coverage: float = 1.0
    critical_segments: tuple[CriticalSegmentRequirement, ...] = ()
    require_tail_latency_inference: bool = False

    def __post_init__(self) -> None:
        for field_name in (
            "max_mean_cost_delta_usd",
            "max_mean_successful_latency_delta_ms",
        ):
            if not isfinite(getattr(self, field_name)):
                raise ValueError(f"{field_name} must be finite")

        for field_name in (
            "max_mean_provider_attempt_delta",
            "max_mean_provider_retry_delta",
        ):
            value = getattr(self, field_name)
            if value is not None and not isfinite(value):
                raise ValueError(f"{field_name} must be finite when configured")

        for field_name in (
            "max_failure_harm_rate",
            "max_accepted_outcome_harm_rate",
            "minimum_candidate_accepted_outcome_rate",
            "minimum_cost_pair_coverage",
            "minimum_failure_pair_coverage",
            "minimum_successful_latency_pair_coverage",
            "minimum_accepted_outcome_pair_coverage",
            "minimum_operational_pair_coverage",
        ):
            value = getattr(self, field_name)
            if not isfinite(value) or not 0 <= value <= 1:
                raise ValueError(f"{field_name} must be between 0 and 1")

        if not isfinite(self.confidence_level) or not 0 < self.confidence_level < 1:
            raise ValueError("confidence_level must be between 0 and 1")
        if (
            isinstance(self.minimum_bootstrap_iterations, bool)
            or self.minimum_bootstrap_iterations < 1_000
        ):
            raise ValueError("minimum_bootstrap_iterations must be at least 1000")

        segment_keys = [(item.tag_key, item.tag_value) for item in self.critical_segments]
        if len(segment_keys) != len(set(segment_keys)):
            raise ValueError("critical_segments must not contain duplicates")


@dataclass(frozen=True)
class DecisionContract:
    change_id: str
    revision: int
    frozen_at: str
    frozen_by: str
    baseline_system_id: str
    baseline_configuration_sha256: str
    candidate_system_id: str
    candidate_configuration_sha256: str
    workload_id: str
    workload_sha256: str
    requirements: DecisionRequirements
    version: str = DECISION_CONTRACT_VERSION

    def __post_init__(self) -> None:
        if self.version != DECISION_CONTRACT_VERSION:
            raise ValueError(f"unsupported decision contract version: {self.version}")
        if isinstance(self.revision, bool) or self.revision < 1:
            raise ValueError("revision must be at least 1")
        if not isinstance(self.requirements, DecisionRequirements):
            raise ValueError("requirements must be DecisionRequirements")
        for field_name in (
            "change_id",
            "frozen_at",
            "frozen_by",
            "baseline_system_id",
            "candidate_system_id",
            "workload_id",
        ):
            value = getattr(self, field_name).strip()
            if not value:
                raise ValueError(f"{field_name} must be non-empty")
            object.__setattr__(self, field_name, value)
        _require_timezone_aware_iso8601(self.frozen_at)
        object.__setattr__(
            self,
            "baseline_configuration_sha256",
            _validated_sha256(
                self.baseline_configuration_sha256,
                "baseline_configuration_sha256",
            ),
        )
        object.__setattr__(
            self,
            "candidate_configuration_sha256",
            _validated_sha256(
                self.candidate_configuration_sha256,
                "candidate_configuration_sha256",
            ),
        )
        object.__setattr__(
            self,
            "workload_sha256",
            _validated_sha256(self.workload_sha256, "workload_sha256"),
        )

    @classmethod
    def freeze(
        cls,
        *,
        change: ChangeRequest,
        requirements: DecisionRequirements,
        frozen_at: str,
        frozen_by: str,
        revision: int = 1,
    ) -> DecisionContract:
        if change.state != ChangeState.DRAFT:
            raise ValueError("decision requirements can only be frozen from a draft change")
        baseline_sha = change.baseline.configuration_sha256
        candidate_sha = change.candidate.configuration_sha256
        workload_sha = change.workload.sha256
        if baseline_sha is None or candidate_sha is None:
            raise ValueError("baseline and candidate configuration SHA-256 values are required")
        if workload_sha is None:
            raise ValueError("workload SHA-256 is required before freezing requirements")
        return cls(
            change_id=change.change_id,
            revision=revision,
            frozen_at=frozen_at,
            frozen_by=frozen_by,
            baseline_system_id=change.baseline.system_id,
            baseline_configuration_sha256=baseline_sha,
            candidate_system_id=change.candidate.system_id,
            candidate_configuration_sha256=candidate_sha,
            workload_id=change.workload.workload_id,
            workload_sha256=workload_sha,
            requirements=requirements,
        )

    @classmethod
    def revise(
        cls,
        *,
        previous: DecisionContract,
        change: ChangeRequest,
        requirements: DecisionRequirements,
        frozen_at: str,
        frozen_by: str,
    ) -> DecisionContract:
        if change.state != ChangeState.REQUIREMENTS_FROZEN:
            raise ValueError("decision contract revision requires REQUIREMENTS_FROZEN state")
        if change.decision_contract_sha256 != previous.content_sha256():
            raise ValueError("previous decision contract does not match the change")
        if previous.change_id != change.change_id:
            raise ValueError("previous decision contract change_id does not match")
        return cls(
            change_id=change.change_id,
            revision=previous.revision + 1,
            frozen_at=frozen_at,
            frozen_by=frozen_by,
            baseline_system_id=previous.baseline_system_id,
            baseline_configuration_sha256=previous.baseline_configuration_sha256,
            candidate_system_id=previous.candidate_system_id,
            candidate_configuration_sha256=previous.candidate_configuration_sha256,
            workload_id=previous.workload_id,
            workload_sha256=previous.workload_sha256,
            requirements=requirements,
        )

    def content_sha256(self) -> str:
        payload = json.dumps(
            asdict(self),
            sort_keys=True,
            separators=(",", ":"),
            ensure_ascii=True,
            allow_nan=False,
        ).encode("utf-8")
        return sha256(payload).hexdigest()


@dataclass(frozen=True)
class ChangeRequest:
    change_id: str
    change_type: ChangeType
    title: str
    reason: str
    baseline: InferenceSystemRef
    candidate: InferenceSystemRef
    workload: WorkloadRef
    evidence_sources: tuple[str, ...] = ()
    state: ChangeState = ChangeState.DRAFT
    decision_contract_sha256: str | None = None
    invalidated_reason: str | None = None
    version: str = CHANGE_REQUEST_VERSION

    def __post_init__(self) -> None:
        if self.version != CHANGE_REQUEST_VERSION:
            raise ValueError(f"unsupported change request version: {self.version}")
        if not isinstance(self.change_type, ChangeType):
            raise ValueError("change_type must be ChangeType")
        if not isinstance(self.state, ChangeState):
            raise ValueError("state must be ChangeState")
        for field_name in ("change_id", "title", "reason"):
            value = getattr(self, field_name).strip()
            if not value:
                raise ValueError(f"{field_name} must be non-empty")
            object.__setattr__(self, field_name, value)
        if self.baseline.system_id == self.candidate.system_id:
            raise ValueError("baseline and candidate system_id values must differ")

        sources = tuple(item.strip() for item in self.evidence_sources)
        if any(not item for item in sources):
            raise ValueError("evidence_sources must not contain empty values")
        if len(sources) != len(set(sources)):
            raise ValueError("evidence_sources must not contain duplicates")
        object.__setattr__(self, "evidence_sources", sources)

        if self.state == ChangeState.DRAFT:
            if self.decision_contract_sha256 is not None:
                raise ValueError("draft changes must not reference a frozen decision contract")
        else:
            if self.decision_contract_sha256 is None:
                raise ValueError("non-draft changes require decision_contract_sha256")
            object.__setattr__(
                self,
                "decision_contract_sha256",
                _validated_sha256(
                    self.decision_contract_sha256,
                    "decision_contract_sha256",
                ),
            )

        if self.state == ChangeState.INVALIDATED:
            if self.invalidated_reason is None or not self.invalidated_reason.strip():
                raise ValueError("invalidated changes require an invalidated_reason")
            object.__setattr__(self, "invalidated_reason", self.invalidated_reason.strip())
        elif self.invalidated_reason is not None:
            raise ValueError("invalidated_reason is only valid for INVALIDATED state")

    def freeze_requirements(self, contract: DecisionContract) -> ChangeRequest:
        if self.state != ChangeState.DRAFT:
            raise ValueError("requirements can only be frozen from DRAFT")
        if contract.change_id != self.change_id:
            raise ValueError("decision contract change_id does not match")
        if contract.baseline_system_id != self.baseline.system_id:
            raise ValueError("decision contract baseline identity does not match")
        if contract.candidate_system_id != self.candidate.system_id:
            raise ValueError("decision contract candidate identity does not match")
        if contract.workload_id != self.workload.workload_id:
            raise ValueError("decision contract workload identity does not match")
        if contract.baseline_configuration_sha256 != self.baseline.configuration_sha256:
            raise ValueError("decision contract baseline configuration does not match")
        if contract.candidate_configuration_sha256 != self.candidate.configuration_sha256:
            raise ValueError("decision contract candidate configuration does not match")
        if contract.workload_sha256 != self.workload.sha256:
            raise ValueError("decision contract workload bytes do not match")
        return replace(
            self,
            state=ChangeState.REQUIREMENTS_FROZEN,
            decision_contract_sha256=contract.content_sha256(),
        )

    def replace_frozen_requirements(
        self,
        *,
        previous: DecisionContract,
        replacement: DecisionContract,
    ) -> ChangeRequest:
        if self.state != ChangeState.REQUIREMENTS_FROZEN:
            raise ValueError("requirements can only be revised before evidence collection")
        if self.decision_contract_sha256 != previous.content_sha256():
            raise ValueError("previous decision contract does not match the change")
        if replacement.change_id != self.change_id:
            raise ValueError("replacement decision contract change_id does not match")
        if replacement.revision != previous.revision + 1:
            raise ValueError("replacement decision contract must increment revision by one")
        identity_fields = (
            "baseline_system_id",
            "baseline_configuration_sha256",
            "candidate_system_id",
            "candidate_configuration_sha256",
            "workload_id",
            "workload_sha256",
        )
        identity_changed = any(
            getattr(previous, field) != getattr(replacement, field)
            for field in identity_fields
        )
        if identity_changed:
            raise ValueError("decision contract revision must not change frozen change identity")
        return replace(self, decision_contract_sha256=replacement.content_sha256())

    def start_evidence_collection(self) -> ChangeRequest:
        return self._transition(
            expected=ChangeState.REQUIREMENTS_FROZEN,
            target=ChangeState.EVIDENCE_COLLECTING,
        )

    def mark_ready_for_decision(self) -> ChangeRequest:
        return self._transition(
            expected=ChangeState.EVIDENCE_COLLECTING,
            target=ChangeState.READY_FOR_DECISION,
        )

    def record_decision(self, outcome: DecisionOutcome) -> ChangeRequest:
        if self.state != ChangeState.READY_FOR_DECISION:
            raise ValueError("a decision can only be recorded from READY_FOR_DECISION")
        if not isinstance(outcome, DecisionOutcome):
            raise ValueError("outcome must be DecisionOutcome")
        state_by_outcome = {
            DecisionOutcome.APPROVE: ChangeState.APPROVED,
            DecisionOutcome.REJECT: ChangeState.REJECTED,
            DecisionOutcome.ABSTAIN: ChangeState.ABSTAINED,
        }
        return replace(self, state=state_by_outcome[outcome])

    def mark_deployed(self) -> ChangeRequest:
        return self._transition(
            expected=ChangeState.APPROVED,
            target=ChangeState.DEPLOYED,
        )

    def invalidate(self, reason: str) -> ChangeRequest:
        if self.state not in {ChangeState.APPROVED, ChangeState.DEPLOYED}:
            raise ValueError("only approved or deployed changes can be invalidated")
        if not reason.strip():
            raise ValueError("invalidation reason must be non-empty")
        return replace(
            self,
            state=ChangeState.INVALIDATED,
            invalidated_reason=reason.strip(),
        )

    def _transition(self, *, expected: ChangeState, target: ChangeState) -> ChangeRequest:
        if self.state != expected:
            raise ValueError(f"invalid change transition: {self.state.value} -> {target.value}")
        return replace(self, state=target)


def _validated_sha256(value: str, field_name: str) -> str:
    normalized = value.strip().lower()
    if len(normalized) != 64 or any(char not in "0123456789abcdef" for char in normalized):
        raise ValueError(f"{field_name} must be a 64-character hexadecimal SHA-256")
    return normalized


def _require_timezone_aware_iso8601(value: str) -> None:
    try:
        parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    except ValueError as exc:
        raise ValueError("frozen_at must be ISO-8601") from exc
    if parsed.tzinfo is None or parsed.utcoffset() is None:
        raise ValueError("frozen_at must include a timezone offset")
