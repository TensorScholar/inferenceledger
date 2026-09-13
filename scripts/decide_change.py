from __future__ import annotations

import argparse
from pathlib import Path

from inference_engine.application.services.benchmarking import (
    MigrationDecisionRequest,
    decide_stored_change,
)


def main() -> int:
    parser = argparse.ArgumentParser(
        prog="decide_change",
        description=(
            "Pair two stored runs, evaluate the pre-registered Change Gate, and write the "
            "authoritative migration decision bundle."
        ),
    )
    parser.add_argument("--experiment-path", required=True)
    parser.add_argument("--sqlite-ledger-path", required=True)
    parser.add_argument("--output-dir", required=True)
    parser.add_argument("--runtime-json", default=None)
    return _run(parser.parse_args())


def _run(args: argparse.Namespace) -> int:
    result = decide_stored_change(
        MigrationDecisionRequest(
            experiment_path=Path(args.experiment_path),
            sqlite_ledger_path=Path(args.sqlite_ledger_path),
            output_dir=Path(args.output_dir),
            runtime_json_path=Path(args.runtime_json) if args.runtime_json else None,
        )
    )
    print(result.message)
    return result.exit_code


if __name__ == "__main__":
    raise SystemExit(main())
