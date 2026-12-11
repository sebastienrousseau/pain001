#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Verify local Markdown links and built HTML author attribution (AGENTS.md 7.1.2)."""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AUTHOR_LINK = '<a href="https://sebastienrousseau.com/" rel="author">Sebastien Rousseau</a>'
MD_LINK = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)(?:\s+\"[^\"]*\")?\)")
FENCED = re.compile(r"(?ms)^[ \t]*(```|~~~).*?^[ \t]*\1[ \t]*$")
INLINE = re.compile(r"`[^`\n]+`")
SKIP_MD = {
    "docs/readme-template.md",
    "docs/adr/template.md",
    ".github/pull_request_template.md",
}


def check_markdown_file(path: Path, root: Path = ROOT) -> list[str]:
    """Return missing relative link targets in a Markdown document."""
    rel = path.relative_to(root).as_posix()
    if rel in SKIP_MD or "templates/" in rel:
        return []
    text = INLINE.sub("", FENCED.sub("", path.read_text("utf-8")))
    errors: list[str] = []
    for raw in MD_LINK.findall(text):
        target = raw.strip("<>").split("#", 1)[0].split("?", 1)[0]
        if (
            not target
            or "://" in target
            or target.startswith(("mailto:", "#"))
        ):
            continue
        resolved = (path.parent / target).resolve()
        if not resolved.exists():
            errors.append(f"{rel}: broken relative link '{raw}'")
    return errors


def check_markdown_tree(root: Path = ROOT) -> list[str]:
    """Check root and docs/ Markdown files for broken relative links."""
    files = [
        *sorted(root.glob("*.md")),
        *sorted((root / "docs").rglob("*.md")),
    ]
    return [
        err
        for path in files
        if "_build" not in path.parts
        for err in check_markdown_file(path, root)
    ]


def check_built_site(site: Path) -> list[str]:
    """Ensure every built HTML page carries the rel='author' attribution link."""
    pages = [
        page
        for page in sorted(site.rglob("*.html"))
        if "<html" in page.read_text("utf-8", errors="replace").lower()
    ]
    if not pages:
        return [f"{site}: no HTML pages found"]
    return [
        f"{page.relative_to(site)}: missing author link"
        for page in pages
        if AUTHOR_LINK not in page.read_text("utf-8", errors="replace")
    ]


def main(argv: list[str] | None = None) -> int:
    """Validate Markdown links and optionally a built HTML directory."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--site", type=Path, help="built HTML directory to verify"
    )
    args = parser.parse_args(argv)

    errors = check_markdown_tree()
    if args.site:
        errors.extend(check_built_site(args.site))
    for err in errors:
        print(f"linkcheck: {err}", file=sys.stderr)
    if not errors:
        print("linkcheck: all Markdown links and HTML author links verified")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
