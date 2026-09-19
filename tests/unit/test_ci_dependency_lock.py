from __future__ import annotations

from scripts.check_ci_dependency_lock import (
    canonicalize_name,
    check_intent,
    dependency_intent_sha256,
    parse_lock,
)


def test_dependency_intent_matches_checked_in_constraints() -> None:
    expected_hash, resolver, pins = parse_lock()

    assert dependency_intent_sha256() == expected_hash
    assert resolver == "pip==25.0.1"
    assert pins["ruff"] == "0.16.8"
    assert pins["mypy"] == "1.20.2"
    assert pins["pytest"] == "8.4.2"
    assert "openai" not in pins
    assert "text-generation" not in pins
    assert "vllm" not in pins
    check_intent()


def test_constraint_names_are_canonicalization_safe() -> None:
    _expected_hash, _resolver, pins = parse_lock()

    assert canonicalize_name("mypy_extensions") == "mypy-extensions"
    assert canonicalize_name("typing.extensions") == "typing-extensions"
    assert len(pins) == len(set(pins))
