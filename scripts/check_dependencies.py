#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Enforce the non-increasing third-party dependency baseline (AGENTS.md 11.4)."""

from __future__ import annotations

import json
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def check_baseline(root: Path = ROOT) -> list[str]:
    """Return errors when locked or direct dependencies exceed the baseline."""
    baseline = json.loads(
        (root / "dependency-baseline.json").read_text("utf-8")
    )
    pyproject = tomllib.loads((root / "pyproject.toml").read_text("utf-8"))
    lock = tomllib.loads((root / "poetry.lock").read_text("utf-8"))

    direct = {
        name
        for name in pyproject["tool"]["poetry"]["dependencies"]
        if name != "python"
    }
    locked_count = len(lock.get("package", []))
    inventory = set(baseline.get("inventory", {}))

    errors: list[str] = []
    if locked_count > baseline["poetry_lock_packages"]:
        errors.append(
            f"poetry.lock has {locked_count} packages, exceeding baseline "
            f"{baseline['poetry_lock_packages']}"
        )
    if len(direct) > baseline["direct_dependencies"]:
        errors.append(
            f"pyproject.toml declares {len(direct)} direct dependencies, "
            f"exceeding baseline {baseline['direct_dependencies']}"
        )
    missing = sorted(direct - inventory)
    if missing:
        errors.append(f"unrecorded direct dependencies: {missing}")
    return errors


def main() -> int:
    """Run the dependency baseline gate and print verdicts."""
    errors = check_baseline()
    for err in errors:
        print(f"dependency-baseline: {err}", file=sys.stderr)
    if not errors:
        print("dependency-baseline: within ceilings and inventory complete")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
