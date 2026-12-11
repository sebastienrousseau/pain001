# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Regression tests for standards v0.0.19 and Tier L3 repository contracts."""

from __future__ import annotations

import re
import subprocess
from pathlib import Path

from scripts.check_api import exported_all, public_min_positional
from scripts.check_dependencies import check_baseline
from scripts.check_links import (
    AUTHOR_LINK,
    check_built_site,
    check_markdown_tree,
)
from scripts.gen_cli_docs import render_completion, render_manpage
from scripts.replay_fuzz_corpus import main as replay_fuzz_main

_HERE = Path(__file__).resolve().parents[1]
ROOT = _HERE.parent if _HERE.name == "mutants" else _HERE


def test_compliance_declaration_is_l3_core() -> None:
    """Repository explicitly declares Tier L3 and core criticality."""
    text = (ROOT / ".compliance.yml").read_text("utf-8")
    assert "tier: L3" in text
    assert "criticality: core" in text
    assert "owner: sebastienrousseau" in text


def test_readme_images_come_exclusively_from_cloudcdn_or_shields() -> None:
    """No README image loads from raw.githubusercontent.com or relative paths."""
    readme = (ROOT / "README.md").read_text("utf-8")
    images = re.findall(r'<img[^>]+src="([^"]+)"', readme)
    assert images
    for url in images:
        assert url.startswith(
            ("https://cloudcdn.pro/", "https://img.shields.io/")
        ), url
    assert "https://cloudcdn.pro/pain001/v1/images/demo-0.0.98.gif" in images


def test_implementation_plan_exists_and_has_canonical_title() -> None:
    """Lead repository carries docs/IMPLEMENTATION-PLAN.md titled 'pain001 - Plan'."""
    plan = (ROOT / "docs/IMPLEMENTATION-PLAN.md").read_text("utf-8")
    assert "\n# pain001 - Plan\n" in plan
    assert "—" not in plan


def test_dependency_baseline_and_fuzz_corpus_replay_pass() -> None:
    """Committed dependency baseline and fuzz seed replay pass cleanly."""
    assert check_baseline(ROOT) == []
    assert replay_fuzz_main() == 0


def test_cli_manpage_and_completions_generate_from_click() -> None:
    """Manpage and shell completions derive from live Click definitions."""
    man = render_manpage()
    assert ".TH PAIN001 1" in man
    assert "generate" in man
    assert "validate" in man
    for shell in ("bash", "zsh", "fish"):
        script = render_completion(shell)
        assert "_PAIN001_COMPLETE" in script


def test_api_ast_helpers_and_markdown_links(tmp_path: Path) -> None:
    """AST public API extractor, Markdown link checker and HTML author check work."""
    assert "process_files" in exported_all(
        (ROOT / "pain001/__init__.py").read_text("utf-8")
    )
    sigs = public_min_positional("def run(a, b, c=1):\n    return a\n")
    assert sigs == {"run": 2}
    assert check_markdown_tree(ROOT) == []

    page = tmp_path / "index.html"
    page.write_text(
        f"<html><body><footer>{AUTHOR_LINK}</footer></body></html>"
    )
    assert check_built_site(tmp_path) == []


def test_gnumakefile_staged_install(tmp_path: Path) -> None:
    """GNUmakefile stages binary wrapper, manpage, completions and licences."""
    subprocess.run(
        ["make", "-f", "GNUmakefile", f"DESTDIR={tmp_path}", "install"],
        cwd=ROOT,
        check=True,
        capture_output=True,
        text=True,
        timeout=60,
    )
    assert (tmp_path / "usr/local/bin/pain001").is_file()
    assert (tmp_path / "usr/local/share/man/man1/pain001.1").is_file()
    assert (
        tmp_path / "usr/local/share/bash-completion/completions/pain001"
    ).is_file()
    assert (tmp_path / "usr/local/share/zsh/site-functions/_pain001").is_file()
    assert (
        tmp_path / "usr/local/share/fish/vendor_completions.d/pain001.fish"
    ).is_file()
