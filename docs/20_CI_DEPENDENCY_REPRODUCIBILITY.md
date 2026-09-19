# CI Dependency Reproducibility

Status: repository/CI reproducibility contract for issue #32.

## Authority model

InferenceLedger separates dependency **intent** from the dependency set used for repository verification.

- `pyproject.toml` is authoritative for package compatibility: supported Python range, runtime dependency ranges, optional extras, and development dependency ranges.
- `requirements/ci-py312-macos-arm64.txt` is authoritative for the exact resolved runtime/development dependency versions used by the repository's Python 3.12 macOS ARM64 CI lane.
- The project itself remains an editable install: `pip install -e ".[dev]"`.
- Provider SDK and local-serving extras remain optional. Ordinary CI does not install `.[providers]` or `.[local-serving]`.

This prevents a fixed repository revision from silently testing against a different runtime/dev dependency graph while avoiding exact transitive pins for normal package consumers.

## Resolver and platform boundary

The CI resolver is pinned to `pip==25.0.1`, matching the resolver used by the successful pre-lock seed resolution on main CI #216.

The checked-in constraint set is intentionally narrow:

- CPython 3.12;
- macOS ARM64;
- repository runtime plus `dev` extra;
- ordinary CI only.

The package compatibility contract remains `>=3.11,<3.13`. A developer on another platform may install from `pyproject.toml`, but that environment is not claimed to be identical to the checked-in CI resolution unless an equivalent platform-specific lock is added and verified.

The constraint file pins package versions, not wheel filenames, hashes, local paths, or architecture-specific artifact names. pip remains responsible for selecting compatible distributions for the declared environment.

PEP 517 isolated build dependencies remain governed by `[build-system]` compatibility intent. That declared intent is included in the stale-lock digest; the exact repository runtime/dev graph and resolver are the locked verification surface.

## CI enforcement

CI performs these gates in order:

1. assert Python 3.12;
2. create a fresh `.venv`;
3. install exactly `pip==25.0.1`;
4. verify that the dependency-intent digest embedded in the constraint file still matches `pyproject.toml`;
5. install the project editable with `.[dev]` under the checked-in constraints;
6. run `pip check`;
7. verify that every installed non-bootstrap distribution exactly matches the checked-in constraint set, with no missing, unexpected, or version-mismatched packages;
8. run Ruff, mypy, and pytest.

`scripts/check_ci_dependency_lock.py` uses only the Python standard library so the intent check can run before project dependencies are installed.

The exact-graph check excludes only the editable project distribution and bootstrap/build tooling (`pip`, `setuptools`, `wheel`). The resolver version is checked separately.

## Regeneration / update procedure

Regenerate only when dependency intent changes deliberately or maintainers explicitly choose to refresh the tested dependency set.

Use a fresh environment on Python 3.12/macOS ARM64:

```bash
python3.12 -m venv .venv-lock-refresh
.venv-lock-refresh/bin/python -m pip install --disable-pip-version-check "pip==25.0.1"
.venv-lock-refresh/bin/python -m pip install --disable-pip-version-check -e ".[dev]"
.venv-lock-refresh/bin/python -m pip check
.venv-lock-refresh/bin/python scripts/check_ci_dependency_lock.py intent-hash
.venv-lock-refresh/bin/python -m pip freeze --exclude-editable
```

Then:

1. replace only the exact-pin body of `requirements/ci-py312-macos-arm64.txt` with the reviewed `pip freeze --exclude-editable` runtime/dev set, excluding bootstrap/build tooling (`pip`, `setuptools`, `wheel`);
2. update the `dependency-intent-sha256` header to the printed digest;
3. keep the resolver header at the intentionally selected pinned pip version unless that resolver change is itself reviewed;
4. verify the candidate:
   ```bash
   .venv-lock-refresh/bin/python scripts/check_ci_dependency_lock.py check-intent
   .venv-lock-refresh/bin/python -m pip install --disable-pip-version-check \
     -c requirements/ci-py312-macos-arm64.txt -e ".[dev]"
   .venv-lock-refresh/bin/python -m pip check
   .venv-lock-refresh/bin/python scripts/check_ci_dependency_lock.py check-installed
   ```
5. review the dependency diff as part of the PR. Do not combine a lock refresh with unrelated dependency modernization.

If `pyproject.toml` dependency intent changes without regenerating the constraints, CI fails before project dependency installation. If the constraint set is incomplete, obsolete, or resolves to a graph different from the checked-in set, the post-install exact-graph check fails.

## Evidence boundary

This mechanism establishes repository build/toolchain reproducibility for the scoped CI environment. It does not validate provider behavior, billing truth, Task-5 execution, customer value, or production readiness.
