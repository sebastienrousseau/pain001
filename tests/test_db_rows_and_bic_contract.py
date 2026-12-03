# Copyright (C) 2023-2026 Pain001. All rights reserved.
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Database row issues and the BIC entry points, pinned exactly.

Both forward their arguments to a shared implementation; a dropped or
defaulted argument still returned a plausible answer, so the weekly
mutation run left those changes alive. These tests pass arguments that
change the answer and compare it whole.
"""

from __future__ import annotations

import pytest

from pain001.csv.validate_csv_data import row_issues
from pain001.db.validate_db_data import db_row_issues
from pain001.exceptions import InvalidBICError
from pain001.validation import bic_validator
from pain001.validation.bic_validator import (
    validate_bic,
    validate_bic_format,
    validate_bic_safe,
)

_ROWS = [{"id": "x"}]


def test_an_empty_table_has_no_issues() -> None:
    assert db_row_issues([]) == []
    assert db_row_issues([], "pain.001.001.03", 5) == []


def test_db_row_issues_forwards_the_message_type_and_first_line() -> None:
    issues = db_row_issues(_ROWS, "pain.001.001.03", 7)
    assert issues == row_issues(_ROWS, "pain.001.001.03", 7)
    assert {issue.line for issue in issues} == {7}
    assert issues != db_row_issues(_ROWS, "pain.008.001.02", 7)


def test_db_row_issues_defaults_to_every_column_from_line_one() -> None:
    issues = db_row_issues(_ROWS)
    assert issues == row_issues(_ROWS, None, 1)
    assert {issue.line for issue in issues} == {1}


def test_db_row_issues_by_keyword() -> None:
    assert db_row_issues(_ROWS, first_line=3) == row_issues(_ROWS, None, 3)


@pytest.fixture
def python_bic(monkeypatch: pytest.MonkeyPatch) -> None:
    """Use the pure-Python check even when pain001-fast is installed."""
    monkeypatch.setattr(bic_validator, "_FAST_AVAILABLE", False)


@pytest.mark.usefixtures("python_bic")
def test_a_valid_bic_passes_both_modes() -> None:
    assert validate_bic("DEUTDEFF") == (True, "")
    assert validate_bic("DEUTDEFF500", strict=False) == (True, "")
    assert validate_bic_safe("DEUTDEFF") is True


@pytest.mark.usefixtures("python_bic")
def test_a_bad_bic_raises_with_every_detail() -> None:
    _, error = validate_bic_format("DEUT1EFF")
    assert error
    with pytest.raises(InvalidBICError) as caught:
        validate_bic("DEUT1EFF", field="debtor_agent_BIC")
    raised = caught.value
    assert raised.bic == "DEUT1EFF"
    assert raised.field == "debtor_agent_BIC"
    assert raised.reason == "Invalid BIC format (ISO 9362)"
    assert error in str(raised)


@pytest.mark.usefixtures("python_bic")
def test_a_bad_bic_in_lenient_mode_returns_the_error() -> None:
    _, error = validate_bic_format("DEUT1EFF")
    assert validate_bic("DEUT1EFF", strict=False) == (False, error)
    assert validate_bic_safe("DEUT1EFF") is False
    assert validate_bic_safe("DEUT1EFF", field="f") is False


def test_validate_bic_safe_uses_the_native_check_when_present(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    calls: list[str] = []

    class _Fast:
        @staticmethod
        def validate_bic(bic: str) -> int:
            calls.append(bic)
            return 0

    monkeypatch.setattr(bic_validator, "_FAST_AVAILABLE", True)
    monkeypatch.setattr(bic_validator, "_fast", _Fast)
    assert validate_bic_safe("DEUTDEFF") is False
    assert calls == ["DEUTDEFF"]


def test_validate_bic_safe_needs_the_native_module_too(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(bic_validator, "_FAST_AVAILABLE", True)
    monkeypatch.setattr(bic_validator, "_fast", None)
    assert validate_bic_safe("DEUTDEFF") is True
    assert validate_bic_safe("DEUT1EFF") is False
