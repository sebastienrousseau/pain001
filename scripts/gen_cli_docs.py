#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Generate the pain001(1) manpage and shell completions from Click definitions."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import click
from click.shell_completion import get_completion_class

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from pain001.cli.cli import cli  # noqa: E402
from pain001.constants import VERSION  # noqa: E402


def _troff_escape(text: str) -> str:
    return text.replace("\\", "\\\\").replace("-", "\\-").replace("'", "\\(aq")


def _format_options(cmd: click.Command) -> list[str]:
    lines: list[str] = []
    for param in cmd.params:
        if not isinstance(param, click.Option):
            continue
        opts = ", ".join(param.opts + param.secondary_opts)
        help_text = " ".join((param.help or "").split())
        lines.append(".TP")
        lines.append(f"\\fB{_troff_escape(opts)}\\fR")
        lines.append(_troff_escape(help_text or "Option."))
    return lines


def render_manpage() -> str:
    """Build troff man(1) source from the live Click command hierarchy."""
    ctx = click.Context(cli, info_name="pain001")
    lines = [
        f'.TH PAIN001 1 "2026-12-11" "pain001 {_troff_escape(VERSION)}" "User Commands"',
        ".SH NAME",
        "pain001 \\- generate and validate ISO 20022 payment files from tabular data",
        ".SH SYNOPSIS",
        ".B pain001",
        "[\\fICOMMAND\\fR] [\\fIOPTIONS\\fR]",
        ".SH DESCRIPTION",
        "Generate and validate ISO 20022 pain.001 and pain.008 XML payment initiation",
        "files from CSV, SQLite, JSON, JSON Lines, Parquet and plugin sources.",
        ".SH COMMANDS",
    ]
    for name in cli.list_commands(ctx):
        sub = cli.get_command(ctx, name)
        if sub is None:
            continue
        summary = " ".join((sub.get_short_help_str(limit=120) or "").split())
        lines.extend(
            [".TP", f"\\fB{_troff_escape(name)}\\fR", _troff_escape(summary)]
        )
    gen = cli.get_command(ctx, "generate")
    if gen is not None:
        lines.append(".SH GENERATE OPTIONS")
        lines.extend(_format_options(gen))
    lines.extend(
        [
            ".SH AUTHOR",
            "Sebastien Rousseau.",
            ".SH SEE ALSO",
            "Full manual at https://docs.pain001.com",
        ]
    )
    return "\n".join(lines) + "\n"


def render_completion(shell: str) -> str:
    """Emit shell completion script for bash, zsh or fish via Click."""
    cls = get_completion_class(shell)
    if cls is None:
        raise ValueError(f"unsupported shell: {shell}")
    comp = cls(cli, {}, "pain001", "_PAIN001_COMPLETE")
    return comp.source()


def main(argv: list[str] | None = None) -> int:
    """Write manpage and/or shell completions under the requested directory."""
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--man-out", type=Path, help="output path for pain001.1"
    )
    parser.add_argument(
        "--completions-dir", type=Path, help="output directory for completions"
    )
    args = parser.parse_args(argv)

    if args.man_out:
        args.man_out.parent.mkdir(parents=True, exist_ok=True)
        args.man_out.write_text(render_manpage(), encoding="utf-8")
    if args.completions_dir:
        args.completions_dir.mkdir(parents=True, exist_ok=True)
        targets = {
            "bash": args.completions_dir / "pain001.bash",
            "zsh": args.completions_dir / "_pain001",
            "fish": args.completions_dir / "pain001.fish",
        }
        for shell, path in targets.items():
            path.write_text(render_completion(shell), encoding="utf-8")
    return 0


if __name__ == "__main__":
    sys.exit(main())
