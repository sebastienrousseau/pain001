# Copyright (C) 2023-2026 Pain001. All rights reserved.
# SPDX-License-Identifier: Apache-2.0 OR MIT
#
# Licensed under either of the Apache License, Version 2.0 or the MIT
# License, at your option. See LICENSE-APACHE and LICENSE-MIT.

"""The published wheel can be rebuilt byte for byte from its source.

Up to 0.0.92 the tag build ran ``poetry build``, which uses the
poetry-core bundled with the Poetry it installs (2.4.0 for Poetry
2.4.1), while ``[build-system]`` asked for any poetry-core. A rebuild
with another backend differs: the wheel's ``WHEEL`` file names the
backend version, and the Python classifiers were derived from
``requires-python`` by whichever backend ran, so poetry-core 2.5.0
added ``Python :: 3.15``, a version CI does not test. The backend is
now one pinned version, the tag build uses it, and the classifiers are
declared.
"""

from __future__ import annotations

import re
import tomllib
from pathlib import Path
from typing import Any

import yaml

ROOT = Path(__file__).resolve().parents[1]
PYPROJECT = tomllib.loads((ROOT / "pyproject.toml").read_text("utf-8"))
JOBS: dict[str, Any] = yaml.load(
    (ROOT / ".github/workflows/ci.yml").read_text(encoding="utf-8"),
    Loader=yaml.BaseLoader,
)["jobs"]
PY = "Programming Language :: Python"


def _locked_backend(name: str) -> str:
    """The poetry-core version a hash-pinned requirements file locks."""
    text = (ROOT / ".github/requirements" / name).read_text("utf-8")
    found = re.findall(r"^poetry-core==(\S+) \\$", text, re.M)
    assert len(found) == 1, name
    return found[0]


def test_the_build_backend_is_the_one_the_release_tools_lock() -> None:
    """``[build-system]`` names exactly the locked poetry-core."""
    locked = _locked_backend("release.txt")
    assert _locked_backend("bootstrap.txt") == locked
    assert PYPROJECT["build-system"]["requires"] == [f"poetry-core=={locked}"]


ACTION = "./.github/actions/build-dist"
BUILD: dict[str, Any] = yaml.load(
    (ROOT / ".github/actions/build-dist/action.yml").read_text("utf-8"),
    Loader=yaml.BaseLoader,
)


def _build_steps(job: str) -> list[dict[str, Any]]:
    return [s for s in JOBS[job]["steps"] if s.get("uses") == ACTION]


def test_the_build_uses_the_locked_backend() -> None:
    """The shared build installs release.txt, never ``poetry build``."""
    run = "\n".join(s.get("run", "") for s in BUILD["runs"]["steps"])
    assert "--require-hashes -r .github/requirements/release.txt" in run
    assert "-m build --no-isolation" in run
    assert "poetry build" not in run


def test_the_build_proves_the_wheel_rebuilds() -> None:
    """A wheel built from the tree must equal the one built from the sdist."""
    run = "\n".join(s.get("run", "") for s in BUILD["runs"]["steps"])
    assert "set -euo pipefail" in run
    assert 'cmp "$wheel"' in run


def test_the_tag_build_and_the_pull_request_check_share_it() -> None:
    """A pull request runs the release's own build step before any tag."""
    assert len(_build_steps("build")) == 1
    assert len(_build_steps("dist")) == 1
    assert "poetry build" not in str(JOBS["build"]["steps"])
    assert JOBS["dist"]["if"] == "${{ !startsWith(github.ref, 'refs/tags/') }}"
    assert JOBS["dist"]["permissions"] == {"contents": "read"}


def test_the_python_classifiers_are_the_tested_versions() -> None:
    """The wheel claims exactly the versions the CI matrix tests."""
    project = PYPROJECT["project"]
    assert "classifiers" not in project["dynamic"]
    claimed = [c for c in project["classifiers"] if c.startswith(PY)]
    matrix = JOBS["quality-gate"]["strategy"]["matrix"]["python-version"]
    assert claimed == [f"{PY} :: 3"] + [f"{PY} :: {v}" for v in matrix]
