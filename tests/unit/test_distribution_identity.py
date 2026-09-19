from __future__ import annotations

import tomllib
from pathlib import Path

from inference_engine.cli import _build_legacy_smoke_parser, _build_parser


def _project_metadata() -> dict[str, object]:
    with Path("pyproject.toml").open("rb") as handle:
        raw = tomllib.load(handle)
    project = raw["project"]
    assert isinstance(project, dict)
    return project


def test_distribution_identity_is_inferenceledger() -> None:
    project = _project_metadata()

    assert project["name"] == "inferenceledger"
    assert "bounded inference-change assurance" in str(project["description"]).lower()
    assert project["urls"] == {
        "Repository": "https://github.com/TensorScholar/inferenceledger"
    }


def test_console_scripts_preserve_legacy_smoke_alias() -> None:
    project = _project_metadata()
    scripts = project["scripts"]

    assert scripts == {
        "inferenceledger": "inference_engine.cli:main",
        "inference-smoke": "inference_engine.cli:smoke_main",
    }


def test_canonical_cli_uses_smoke_subcommand() -> None:
    args = _build_parser().parse_args(["smoke", "--prompt", "hello"])

    assert args.command == "smoke"
    assert args.prompt == "hello"
    assert args.provider == "openai"


def test_legacy_smoke_parser_remains_flat_compatible() -> None:
    args = _build_legacy_smoke_parser().parse_args(["--prompt", "hello"])

    assert not hasattr(args, "command")
    assert args.prompt == "hello"
    assert args.provider == "openai"


def test_internal_import_package_remains_inference_engine() -> None:
    import inference_engine

    assert inference_engine is not None
    assert Path("src/inference_engine").is_dir()
    assert Path("inference_engine/__init__.py").is_file()
