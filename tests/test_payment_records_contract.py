# Copyright (C) 2023-2026 Pain001. All rights reserved.
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Record normalisation pinned value by value.

The property tests check that amounts round-trip and totals add up, but
not the exact error text, the alias precedence or the XSD coercions of
single fields, so the weekly mutation run left about forty changes to
:mod:`pain001.xml.payment_records` alive. Each behaviour is pinned here
with literal inputs and outputs.
"""

from __future__ import annotations

from decimal import Decimal
from typing import Any

import pytest

from pain001.exceptions import PaymentValidationError
from pain001.xml.payment_records import (
    _as_boolean,
    _as_date,
    _as_datetime,
    _canonicalize_keys,
    _coerce_temporal_and_boolean,
    _format_amount,
    _normalize_financial_fields,
    _RowChanges,
)


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        ("10", "10.00"),
        (" 10.5 ", "10.50"),
        ("0.01", "0.01"),
        (7, "7.00"),
        (2.5, "2.50"),
        (Decimal("3.10"), "3.10"),
        ("1E+2", "100.00"),
    ],
)
def test_amounts_become_two_decimal_strings(value: Any, expected: str) -> None:
    assert _format_amount(value, 1) == expected


@pytest.mark.parametrize("value", [None, "", "   "])
def test_a_missing_amount_names_its_row(value: Any) -> None:
    with pytest.raises(PaymentValidationError) as caught:
        _format_amount(value, 4)
    assert str(caught.value) == "Row 4: payment_amount is required"
    assert caught.value.field == "payment_amount"


def test_a_non_number_names_its_row_and_value() -> None:
    with pytest.raises(PaymentValidationError) as caught:
        _format_amount("ten", 2)
    assert str(caught.value) == "Row 2: payment_amount 'ten' is not a number"
    assert caught.value.field == "payment_amount"
    assert caught.value.__cause__ is not None


@pytest.mark.parametrize("value", ["0", "0.00", "-1", "NaN", "Infinity"])
def test_a_non_positive_or_infinite_amount_is_refused(value: str) -> None:
    with pytest.raises(PaymentValidationError) as caught:
        _format_amount(value, 3)
    assert str(caught.value) == (
        f"Row 3: payment_amount must be a positive amount, got {value!r}"
    )
    assert caught.value.field == "payment_amount"


@pytest.mark.parametrize("value", ["1.001", 0.1 + 0.2])
def test_more_than_two_decimals_is_refused(value: Any) -> None:
    with pytest.raises(PaymentValidationError) as caught:
        _format_amount(value, 5)
    assert str(caught.value) == (
        f"Row 5: payment_amount {value!r} has more than two "
        "decimal places; round it explicitly before generating"
    )
    assert caught.value.field == "payment_amount"


def test_aliases_map_to_canonical_keys() -> None:
    row = {
        "amount": "1",
        "execution_date": "2026-01-01",
        "DEBTOR_ACCOUNT_IBAN": "DE89",
        "creditor_agent_bic": "BIC",
        "other": "kept",
    }
    assert _canonicalize_keys(row) == {
        **row,
        "payment_amount": "1",
        "requested_execution_date": "2026-01-01",
        "debtor_account_IBAN": "DE89",
        "creditor_agent_BIC": "BIC",
    }


def test_currency_spellings_mirror_each_other() -> None:
    assert _canonicalize_keys({"currency": "EUR"}) == {
        "currency": "EUR",
        "payment_currency": "EUR",
    }
    assert _canonicalize_keys({"payment_currency": "USD"}) == {
        "payment_currency": "USD",
        "currency": "USD",
    }


def test_an_alias_fills_only_a_blank_canonical_key() -> None:
    assert (
        _canonicalize_keys({"payment_amount": "5", "amount": "6"})[
            "payment_amount"
        ]
        == "5"
    )
    assert (
        _canonicalize_keys({"payment_amount": " ", "amount": "6"})[
            "payment_amount"
        ]
        == "6"
    )
    assert (
        _canonicalize_keys({"payment_amount": None, "amount": "6"})[
            "payment_amount"
        ]
        == "6"
    )


def test_canonical_keys_are_left_alone() -> None:
    row = {"debtor_account_IBAN": "X"}
    result = _canonicalize_keys(row)
    assert result == row
    assert result is not row


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("2026-01-02", "2026-01-02T00:00:00"),
        ("2026-01-02 03:04", "2026-01-02T03:04"),
        ("2026-01-02 03:04:05", "2026-01-02T03:04:05"),
        ("2026-01-02T03:04:05", "2026-01-02T03:04:05"),
        ("x2026-01-02", "x2026-01-02"),
        ("2026-01-02x", "2026-01-02x"),
        ("2026-01-02 03:04 ", "2026-01-02 03:04 "),
    ],
)
def test_as_datetime(text: str, expected: str) -> None:
    assert _as_datetime(text) == expected


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("2026-01-02T03:04:05", "2026-01-02"),
        ("2026-01-02 03:04", "2026-01-02"),
        ("2026-01-02", "2026-01-02"),
        ("2026-01-02x", "2026-01-02x"),
        ("x2026-01-02T03", "x2026-01-02T03"),
    ],
)
def test_as_date(text: str, expected: str) -> None:
    assert _as_date(text) == expected


@pytest.mark.parametrize(
    ("text", "expected"),
    [
        ("TRUE", "true"),
        (" False ", "false"),
        ("yes", "yes"),
        (" maybe ", " maybe "),
    ],
)
def test_as_boolean(text: str, expected: str) -> None:
    assert _as_boolean(text) == expected


def test_coercion_strips_dates_but_keeps_unmatched_spacing() -> None:
    row = {
        "date": " 2026-01-02 ",
        "requested_execution_date": " 2026-01-02T10:00:00 ",
        "reference_date": "2026-03-04 05:06",
        "batch_booking": " TRUE ",
        "other": " 2026-01-02 ",
    }
    assert _coerce_temporal_and_boolean(row) == {
        "date": "2026-01-02T00:00:00",
        "requested_execution_date": "2026-01-02",
        "reference_date": "2026-03-04",
        "batch_booking": "true",
        "other": " 2026-01-02 ",
    }
    untouched = {
        "date": " soon ",
        "batch_booking": " maybe ",
        "reference_date": 5,
    }
    assert _coerce_temporal_and_boolean(dict(untouched)) == untouched


def test_normalised_rows_carry_totals_and_xsd_booleans() -> None:
    rows = [
        {"amount": "1.10", "batch_booking": True, "flag": False, "n": 1},
        {"payment_amount": 2, "date": "2026-01-02", "nb_of_txs": 99},
    ]
    normalized, nb_of_txs, ctrl_sum = _normalize_financial_fields(rows)
    assert (nb_of_txs, ctrl_sum) == ("2", "3.10")
    assert normalized == [
        {
            "amount": "1.10",
            "payment_amount": "1.10",
            "batch_booking": "true",
            "flag": "false",
            "n": 1,
            "nb_of_txs": 2,
            "ctrl_sum": 3.1,
        },
        {
            "payment_amount": "2.00",
            "date": "2026-01-02T00:00:00",
            "nb_of_txs": 2,
            "ctrl_sum": 3.1,
        },
    ]
    assert rows[0] == {
        "amount": "1.10",
        "batch_booking": True,
        "flag": False,
        "n": 1,
    }


def test_a_bad_amount_names_its_one_based_row() -> None:
    with pytest.raises(PaymentValidationError) as caught:
        _normalize_financial_fields([{"payment_amount": "1"}, {}])
    assert str(caught.value) == "Row 2: payment_amount is required"


def test_compact_rows_keep_only_the_changes() -> None:
    row = {"payment_amount": "1", "name": "N", "batch_booking": False}
    normalized, _, _ = _normalize_financial_fields([row], compact=True)
    changes = normalized[0]
    assert isinstance(changes, _RowChanges)
    assert dict(changes) == {
        "payment_amount": "1.00",
        "batch_booking": "false",
        "nb_of_txs": 1,
        "ctrl_sum": 1.0,
    }
    assert changes["name"] == "N"
    assert changes.get("name") == "N"
    assert changes.get("absent", "d") == "d"
    assert "name" in changes
    assert "absent" not in changes


def test_a_spaced_boolean_is_written_back_trimmed() -> None:
    assert _coerce_temporal_and_boolean({"batch_booking": " true "}) == {
        "batch_booking": "true"
    }


def test_a_non_text_first_date_field_does_not_skip_the_next() -> None:
    row = {"date": 1, "reference_date": "2026-03-04 05:06"}
    assert _coerce_temporal_and_boolean(row) == {
        "date": 1,
        "reference_date": "2026-03-04",
    }


def test_every_python_boolean_becomes_xsd_lower_case() -> None:
    rows = [{"payment_amount": "1", "yes": True, "no": False}]
    normalized, _, _ = _normalize_financial_fields(rows)
    assert (normalized[0]["yes"], normalized[0]["no"]) == ("true", "false")
