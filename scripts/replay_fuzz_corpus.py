#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""deterministically replay the committed fuzz/corpus seeds without Atheris.

Executed by ``make check`` so every push replays the seed and regression
corpus even on platforms or environments where libFuzzer/Atheris is absent
(AGENTS.md section 6.1).
"""

from __future__ import annotations

import contextlib
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from pain001.check import check_document  # noqa: E402
from pain001.validation.bic_validator import validate_bic_format  # noqa: E402
from pain001.validation.charset import sanitize_to_charset  # noqa: E402
from pain001.validation.iban_validator import (  # noqa: E402
    validate_iban,
    validate_iban_checksum,
    validate_iban_safe,
)


def replay_one(seed: Path) -> None:
    """Exercise all raw-input validators and XML check path on one seed."""
    raw = seed.read_bytes()
    text = raw.decode("utf-8", errors="replace")

    validate_iban_safe(text)
    validate_iban_checksum(text)
    validate_iban(text, strict=False)
    validate_bic_format(text)

    cleaned = sanitize_to_charset(text)
    if sanitize_to_charset(cleaned) != cleaned:
        raise AssertionError(f"non-idempotent charset sanitisation on {seed}")

    if seed.suffix == ".xml":
        with contextlib.suppress(ValueError):
            check_document(raw)


def main() -> int:
    """Replay every file under fuzz/corpus/."""
    corpus = ROOT / "fuzz" / "corpus"
    seeds = sorted(p for p in corpus.iterdir() if p.is_file())
    if not seeds:
        print(
            "fuzz-corpus: no seed files found in fuzz/corpus/", file=sys.stderr
        )
        return 1
    for seed in seeds:
        replay_one(seed)
    print(f"fuzz-corpus: replayed {len(seeds)} seed(s) cleanly")
    return 0


if __name__ == "__main__":
    sys.exit(main())
