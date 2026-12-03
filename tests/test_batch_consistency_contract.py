# Copyright (C) 2023-2026 Pain001. All rights reserved.
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""The one-PmtInf rule, pinned by its exact message and alias chain.

Tests that only checked that a conflicting batch raised let a changed
message, a lost row number or a broken alias chain through, so the
weekly mutation run left those changes alive. These compare the error
text whole and walk every branch of ``_effective``.
"""

from __future__ import annotations

import pytest

from pain001.exceptions import PaymentValidationError
from pain001.xml.batch_consistency import (
    _effective,
    require_single_payment_information,
)


def _message(message_type: str, conflicts: str) -> str:
    return (
        f"Rows for {message_type} do not share one payment "
        f"information block: {conflicts} differ. The "
        "file carries one PmtInf, so these columns take one value "
        "per file: split the rows so each file holds one batch "
        "(one debtor for a transfer, one creditor for a debit)."
    )


def test_every_conflicting_column_is_named_with_its_first_row() -> None:
    rows = [
        {"debtor_name": "A", "charge_bearer": "SLEV"},
        {"debtor_name": "A"},
        {"debtor_name": "B", "charge_bearer": "SLEV"},
        {"debtor_name": "C", "charge_bearer": "DEBT"},
    ]
    with pytest.raises(PaymentValidationError) as caught:
        require_single_payment_information(rows, "pain.001.001.03")
    assert str(caught.value) == _message(
        "pain.001.001.03",
        "debtor_name (row 1 vs row 3), charge_bearer (row 1 vs row 4)",
    )
    assert caught.value.field == "records"


def test_blank_later_rows_inherit_the_header() -> None:
    rows = [{"debtor_name": "A"}, {"debtor_name": " "}, {"debtor_name": None}]
    require_single_payment_information(rows, "pain.001.001.09")


def test_a_value_only_a_later_row_carries_conflicts() -> None:
    rows = [{"debtor_name": "A"}, {"debtor_name": "A", "debtor_lei": "L"}]
    with pytest.raises(PaymentValidationError) as caught:
        require_single_payment_information(rows, "pain.001.001.09")
    assert str(caught.value) == _message(
        "pain.001.001.09", "debtor_lei (row 1 vs row 2)"
    )


def test_an_unknown_message_type_is_left_to_the_registry() -> None:
    rows = [{"debtor_name": "A"}, {"debtor_name": "B"}]
    require_single_payment_information(rows, "pain.001.001.99")


def test_the_v05_country_column_follows_its_alias() -> None:
    rows = [
        {"debtor_country_code": "DE"},
        {"debtor_country": "DE"},
        {"debtor_country_code": "", "debtor_country": "FR"},
    ]
    with pytest.raises(PaymentValidationError) as caught:
        require_single_payment_information(rows, "pain.001.001.05")
    assert str(caught.value) == _message(
        "pain.001.001.05", "debtor_country_code (row 1 vs row 3)"
    )


@pytest.mark.parametrize(
    ("row", "column", "expected"),
    [
        ({"a": " X "}, ("a",), "X"),
        ({"a": None, "b": "Y"}, ("a", "b"), "Y"),
        ({"a": "  ", "b": "Y"}, ("a", "b"), "Y"),
        ({"a": "Z", "b": "Y"}, ("a", "b"), "Z"),
        ({}, ("a", "b"), ""),
        ({"a": 0}, ("a",), "0"),
        ({"batch_booking": " TRUE "}, ("batch_booking",), "true"),
        ({"debtor_name": "ACME"}, ("debtor_name",), "ACME"),
    ],
)
def test_effective_value(row: dict, column: tuple, expected: str) -> None:
    assert _effective(row, column) == expected


def test_batch_booking_compares_without_case() -> None:
    rows = [{"batch_booking": "TRUE"}, {"batch_booking": "true"}]
    require_single_payment_information(rows, "pain.001.001.03")
