# Copyright (C) 2023-2026 Pain001. All rights reserved.
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Only an upper-case ``Z`` is read as UTC in a CSV date-time.

``datetime.fromisoformat`` refuses a lower-case ``z``, and the
validator rewrites only the upper-case suffix to ``+00:00``, so a
lower-case one stays invalid. The weekly mutation run left a validator
that rewrote either case alive.
"""

from __future__ import annotations

import pytest

from pain001.csv.validate_csv_data import _validate_datetime


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        ("2026-01-02T03:04:05Z", True),
        ("2026-01-02T03:04:05+01:00", True),
        ("2026-01-02", True),
        ("2026-01-02T03:04:05z", False),
        ("2026-13-02", False),
        ("soon", False),
    ],
)
def test_validate_datetime(value: str, expected: bool) -> None:
    assert _validate_datetime(value) is expected
