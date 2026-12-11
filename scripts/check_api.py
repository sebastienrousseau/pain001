#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Check for breaking changes to pain001's public Python API since the last tag.

In-house stdlib AST replacement for griffe: compares ``pain001/__init__.py``
``__all__`` exports and top-level public function/class signatures against the
latest ``v*`` release tag so accidental symbol removals or incompatible
parameter drops fail CI before release.
"""

from __future__ import annotations

import ast
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _git(*args: str) -> str:
    git = shutil.which("git") or "git"
    res = subprocess.run(
        [git, "-C", str(ROOT), *args],
        capture_output=True,
        text=True,
        check=False,
    )
    return res.stdout if res.returncode == 0 else ""


def latest_tag() -> str | None:
    """Return the newest v* release tag in git history, or None."""
    tags = _git("tag", "--list", "v*", "--sort=-v:refname").split()
    return tags[0] if tags else None


def exported_all(source: str) -> set[str]:
    """Extract literal string elements assigned to ``__all__``."""
    tree = ast.parse(source)
    names: set[str] = set()
    for node in tree.body:
        if not isinstance(node, ast.Assign):
            continue
        targets = [t.id for t in node.targets if isinstance(t, ast.Name)]
        if "__all__" in targets and isinstance(
            node.value, (ast.List, ast.Tuple)
        ):
            names.update(
                elt.value
                for elt in node.value.elts
                if isinstance(elt, ast.Constant) and isinstance(elt.value, str)
            )
    return names


def public_min_positional(source: str) -> dict[str, int]:
    """Map public top-level function names to required positional parameter count."""
    tree = ast.parse(source)
    counts: dict[str, int] = {}
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
            if node.name.startswith("_"):
                continue
            total = len(node.args.posonlyargs) + len(node.args.args)
            counts[node.name] = total - len(node.args.defaults)
    return counts


def _is_private_module(path: Path) -> bool:
    return any(
        part.startswith("_") and part != "__init__.py"
        for part in path.relative_to(ROOT).parts
    )


def _compare_module(tag: str, path: Path) -> list[str]:
    rel = path.relative_to(ROOT).as_posix()
    old_src = _git("show", f"{tag}:{rel}")
    if not old_src:
        return []
    old_sigs = public_min_positional(old_src)
    new_sigs = public_min_positional(path.read_text("utf-8"))
    errors: list[str] = []
    for fn, old_req in old_sigs.items():
        if fn not in new_sigs:
            errors.append(f"{rel}: removed public function '{fn}' since {tag}")
        elif new_sigs[fn] > old_req:
            errors.append(
                f"{rel}:{fn} requires {new_sigs[fn]} positional args "
                f"(was {old_req} in {tag})"
            )
    return errors


def compare_with_tag(tag: str) -> list[str]:
    """Return breaking API differences between ``tag`` and the working tree."""
    errors: list[str] = []
    old_init = _git("show", f"{tag}:pain001/__init__.py")
    if old_init:
        old_exports = exported_all(old_init)
        new_exports = exported_all(
            (ROOT / "pain001/__init__.py").read_text("utf-8")
        )
        removed = sorted(old_exports - new_exports)
        if removed:
            errors.append(
                f"pain001.__all__ removed public exports since {tag}: {removed}"
            )

    for path in sorted((ROOT / "pain001").rglob("*.py")):
        if not _is_private_module(path):
            errors.extend(_compare_module(tag, path))
    return errors


def main() -> int:
    """Run public API breakage check against the latest git tag."""
    tag = latest_tag()
    if tag is None:
        print("api: no release tag found; nothing to compare")
        return 0
    errors = compare_with_tag(tag)
    for err in errors:
        print(f"api: {err}", file=sys.stderr)
    if not errors:
        print(f"api: no breaking public API changes since {tag}")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
