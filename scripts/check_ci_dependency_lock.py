from __future__ import annotations

import argparse
import hashlib
import importlib.metadata
import json
import re
import sys
import tomllib
from pathlib import Path

LOCK_PATH = Path("requirements/ci-py312-macos-arm64.txt")
PYPROJECT_PATH = Path("pyproject.toml")
INTENT_PREFIX = "# dependency-intent-sha256: "
RESOLVER_PREFIX = "# resolver: "
BOOTSTRAP_DISTRIBUTIONS = {"pip", "setuptools", "wheel"}


def canonicalize_name(name: str) -> str:
    return re.sub(r"[-_.]+", "-", name).lower()


def _load_pyproject(path: Path) -> dict[str, object]:
    with path.open("rb") as handle:
        return tomllib.load(handle)


def dependency_intent(path: Path = PYPROJECT_PATH) -> dict[str, object]:
    raw = _load_pyproject(path)
    project = raw["project"]
    if not isinstance(project, dict):
        raise ValueError("[project] must be a table")
    optional = project.get("optional-dependencies", {})
    if not isinstance(optional, dict):
        raise ValueError("[project.optional-dependencies] must be a table")
    build_system = raw.get("build-system", {})
    if not isinstance(build_system, dict):
        raise ValueError("[build-system] must be a table")

    dependencies = project.get("dependencies", [])
    dev = optional.get("dev", [])
    build_requires = build_system.get("requires", [])
    if not isinstance(dependencies, list) or not isinstance(dev, list):
        raise ValueError("project dependencies and dev dependencies must be lists")
    if not isinstance(build_requires, list):
        raise ValueError("build-system.requires must be a list")

    requires_python = project.get("requires-python")
    if not isinstance(requires_python, str):
        raise ValueError("project.requires-python must be a string")

    return {
        "requires-python": requires_python,
        "dependencies": sorted(str(item) for item in dependencies),
        "dev": sorted(str(item) for item in dev),
        "build-system": sorted(str(item) for item in build_requires),
    }


def dependency_intent_sha256(path: Path = PYPROJECT_PATH) -> str:
    payload = json.dumps(
        dependency_intent(path),
        sort_keys=True,
        separators=(",", ":"),
    ).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def parse_lock(path: Path = LOCK_PATH) -> tuple[str, str, dict[str, str]]:
    intent_hash: str | None = None
    resolver: str | None = None
    pins: dict[str, str] = {}

    for raw_line in path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line:
            continue
        if line.startswith(INTENT_PREFIX):
            intent_hash = line.removeprefix(INTENT_PREFIX).strip()
            continue
        if line.startswith(RESOLVER_PREFIX):
            resolver = line.removeprefix(RESOLVER_PREFIX).strip()
            continue
        if line.startswith("#"):
            continue
        if line.count("==") != 1:
            raise ValueError(f"constraint must be an exact pin: {raw_line}")
        name, version = line.split("==", 1)
        canonical = canonicalize_name(name.strip())
        if not canonical or not version.strip():
            raise ValueError(f"invalid exact pin: {raw_line}")
        if canonical in pins:
            raise ValueError(f"duplicate constraint for {canonical}")
        pins[canonical] = version.strip()

    if intent_hash is None:
        raise ValueError("dependency-intent-sha256 header is missing")
    if resolver is None:
        raise ValueError("resolver header is missing")
    if not pins:
        raise ValueError("constraint set is empty")
    return intent_hash, resolver, pins


def check_intent(
    pyproject_path: Path = PYPROJECT_PATH,
    lock_path: Path = LOCK_PATH,
) -> None:
    expected_hash, _resolver, _pins = parse_lock(lock_path)
    actual_hash = dependency_intent_sha256(pyproject_path)
    if actual_hash != expected_hash:
        raise RuntimeError(
            "CI dependency constraints are stale: dependency intent changed "
            f"(lock={expected_hash}, pyproject={actual_hash}). "
            "Regenerate requirements/ci-py312-macos-arm64.txt."
        )


def _project_distribution_name(pyproject_path: Path = PYPROJECT_PATH) -> str:
    raw = _load_pyproject(pyproject_path)
    project = raw["project"]
    if not isinstance(project, dict) or not isinstance(project.get("name"), str):
        raise ValueError("project.name must be a string")
    return canonicalize_name(project["name"])


def installed_distribution_versions() -> dict[str, str]:
    installed: dict[str, str] = {}
    for dist in importlib.metadata.distributions():
        name = dist.metadata.get("Name")
        if not name:
            continue
        canonical = canonicalize_name(name)
        if canonical in installed and installed[canonical] != dist.version:
            raise RuntimeError(f"multiple installed versions detected for {canonical}")
        installed[canonical] = dist.version
    return installed


def check_installed(
    pyproject_path: Path = PYPROJECT_PATH,
    lock_path: Path = LOCK_PATH,
) -> None:
    check_intent(pyproject_path, lock_path)
    _intent_hash, resolver, expected = parse_lock(lock_path)

    if resolver != "pip==25.0.1":
        raise RuntimeError(f"unsupported resolver declaration: {resolver}")
    pip_version = importlib.metadata.version("pip")
    if pip_version != "25.0.1":
        raise RuntimeError(f"resolver drift: expected pip 25.0.1, found {pip_version}")

    installed = installed_distribution_versions()
    project_name = _project_distribution_name(pyproject_path)
    ignored = BOOTSTRAP_DISTRIBUTIONS | {project_name}
    observed = {name: version for name, version in installed.items() if name not in ignored}

    missing = sorted(set(expected) - set(observed))
    unexpected = sorted(set(observed) - set(expected))
    mismatched = sorted(
        name
        for name in set(expected) & set(observed)
        if expected[name] != observed[name]
    )
    if missing or unexpected or mismatched:
        details = {
            "missing": {name: expected[name] for name in missing},
            "unexpected": {name: observed[name] for name in unexpected},
            "mismatched": {
                name: {"expected": expected[name], "observed": observed[name]}
                for name in mismatched
            },
        }
        raise RuntimeError(
            "installed dependency graph does not match the checked-in CI constraints: "
            + json.dumps(details, sort_keys=True)
        )


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Verify InferenceLedger CI dependency constraints."
    )
    parser.add_argument(
        "command",
        choices=("intent-hash", "check-intent", "check-installed"),
    )
    args = parser.parse_args()

    try:
        if args.command == "intent-hash":
            print(dependency_intent_sha256())
        elif args.command == "check-intent":
            check_intent()
            print("dependency intent matches checked-in constraints")
        else:
            check_installed()
            print("installed dependency graph matches checked-in constraints")
    except (OSError, ValueError, RuntimeError, importlib.metadata.PackageNotFoundError) as exc:
        print(f"dependency-lock-error: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
