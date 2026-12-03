# Copyright (C) 2023-2026 Pain001. All rights reserved.
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""The pain.001.001.09-13 template context, pinned key by key.

The golden files render rows that carry only the mandatory columns, so
a preparer that read an optional column under the wrong name, or
dropped a default, rendered the same bytes and no test noticed (the
weekly mutation run left 67 such changes alive). These tests give every
optional column a distinct value and compare the whole context, and
pin the defaults a row without them gets.
"""

from __future__ import annotations

from typing import Any

import pytest

from pain001.exceptions import PaymentValidationError
from pain001.xml.message_registry import (
    _ALIAS_HINT,
    _boolean,
    _missing,
    _one_of_missing,
    _prepare_xml_data_v09_to_v12,
    _require_fields,
    get_message_definition,
)

_ADDRESS_KEYS = (
    "street_name",
    "building_number",
    "postal_code",
    "town_name",
    "country_subdivision",
    "country_code",
    "address_line",
)


def _address_columns(prefix: str) -> dict[str, str]:
    return {f"{prefix}_{k}": f" {prefix}-{k} " for k in _ADDRESS_KEYS}


def _address(prefix: str) -> dict[str, str]:
    return {k: f"{prefix}-{k}" for k in _ADDRESS_KEYS}


def _agent_columns(prefix: str) -> dict[str, str]:
    return {
        f"{prefix}_{k}": f" {prefix}-{k} "
        for k in (
            "BIC",
            "clearing_system",
            "member_id",
            "name",
            "town_name",
            "country_subdivision",
            "country_code",
        )
    }


def _agent(prefix: str) -> dict[str, Any]:
    return {
        "bic": f"{prefix}-BIC",
        "clearing_system": f"{prefix}-clearing_system",
        "member_id": f"{prefix}-member_id",
        "name": f"{prefix}-name",
        "address": {
            "town_name": f"{prefix}-town_name",
            "country_subdivision": f"{prefix}-country_subdivision",
            "country_code": f"{prefix}-country_code",
        },
    }


def _account_columns(prefix: str) -> dict[str, str]:
    return {
        f"{prefix}_{k}": f" {prefix}-{k} "
        for k in ("IBAN", "number", "scheme", "scheme_proprietary", "currency")
    }


def _account(prefix: str) -> dict[str, str]:
    return {
        "iban": f"{prefix}-IBAN",
        "number": f"{prefix}-number",
        "scheme": f"{prefix}-scheme",
        "scheme_proprietary": f"{prefix}-scheme_proprietary",
        "currency": f"{prefix}-currency",
    }


def _party_columns(prefix: str) -> dict[str, str]:
    return {
        f"{prefix}_{k}": f" {prefix}-{k} "
        for k in ("lei", "id", "id_scheme", "id_scheme_proprietary")
    }


def _party(prefix: str) -> dict[str, str]:
    return {
        "lei": f"{prefix}-lei",
        "id": f"{prefix}-id",
        "id_scheme": f"{prefix}-id_scheme",
        "id_scheme_proprietary": f"{prefix}-id_scheme_proprietary",
    }


def _full_row(payment_id: str, reference_type: str) -> dict[str, Any]:
    """A row with every column the preparer reads, each distinct."""
    return {
        "id": "MSG-1",
        "date": "2026-01-02T03:04:05",
        "nb_of_txs": 7,
        "ctrl_sum": 30.5,
        "initiator_name": "Initiator",
        **_address_columns("initiator"),
        **_party_columns("initiator"),
        "payment_id": payment_id,
        "payment_information_id": " PMTINF-1 ",
        "payment_method": "CHK",
        "batch_booking": "TRUE",
        "instruction_priority": " HIGH ",
        "service_level_code": " SEPA ",
        "local_instrument_code": " INST ",
        "local_instrument_proprietary": " LIP ",
        "category_purpose_code": " SALA ",
        "requested_execution_date": " 2026-01-05 ",
        "requested_execution_datetime": " 2026-01-05T09:00:00 ",
        "debtor_name": "Debtor",
        **_address_columns("debtor"),
        **_party_columns("debtor"),
        **_account_columns("debtor_account"),
        **_agent_columns("debtor_agent"),
        "ultimate_debtor_name": " Ultimate Debtor ",
        "charge_bearer": "DEBT",
        "instruction_id": f" INSTR-{payment_id} ",
        "uetr": " 8f0c7bba-6a0f-4b7e-9d3a-111111111111 ",
        "payment_amount": "10.25",
        "payment_currency": " EUR ",
        **_agent_columns("creditor_agent"),
        "creditor_name": "Creditor",
        **_address_columns("creditor"),
        **_account_columns("creditor_account"),
        "ultimate_creditor_name": " Ultimate Creditor ",
        "purpose_code": " GDDS ",
        "regulatory_reporting_indicator": " CRED ",
        "regulatory_reporting_country": " BE ",
        "regulatory_reporting_code": " 101 ",
        "regulatory_reporting_info": " goods ",
        "remittance_information": "Invoice 1",
        "creditor_reference": " RF18539007547034 ",
        "creditor_reference_type": reference_type,
        "creditor_reference_issuer": " Issuer ",
        "additional_remittance_information": " more ",
        "supplementary_data": "<Envlp/>",
    }


def _full_transaction(payment_id: str, reference_type: str) -> dict[str, Any]:
    return {
        "instruction_id": f"INSTR-{payment_id}",
        "payment_id": payment_id,
        "uetr": "8f0c7bba-6a0f-4b7e-9d3a-111111111111",
        "payment_amount": "10.25",
        "payment_currency": "EUR",
        "charge_bearer": "DEBT",
        "creditor_agent": _agent("creditor_agent"),
        "creditor_agent_BIC": "creditor_agent-BIC",
        "creditor_name": "Creditor",
        "creditor_address": _address("creditor"),
        "creditor_account": _account("creditor_account"),
        "creditor_account_IBAN": "creditor_account-IBAN",
        "ultimate_creditor_name": "Ultimate Creditor",
        "purpose_code": "GDDS",
        "regulatory": {
            "indicator": "CRED",
            "country": "BE",
            "code": "101",
            "info": "goods",
        },
        "remittance_information": "Invoice 1",
        "creditor_reference": "RF18539007547034",
        "creditor_reference_type": reference_type,
        "creditor_reference_is_code": reference_type == "SCOR",
        "creditor_reference_issuer": "Issuer",
        "additional_remittance_information": "more",
        "supplementary_data": "<Envlp/>",
    }


def test_every_optional_column_reaches_the_context() -> None:
    rows = [_full_row("P-1", "SCOR"), _full_row("P-2", "OTHER")]
    assert _prepare_xml_data_v09_to_v12(rows) == {
        "id": "MSG-1",
        "date": "2026-01-02T03:04:05",
        "nb_of_txs": 7,
        "ctrl_sum": 30.5,
        "initiator_name": "Initiator",
        "initiator_address": _address("initiator"),
        "initiator": _party("initiator"),
        "payment_id": "P-1",
        "payment_information_id": "PMTINF-1",
        "payment_method": "CHK",
        "batch_booking": "true",
        "payment_nb_of_txs": 7,
        "payment_type": {
            "instruction_priority": "HIGH",
            "service_level_code": "SEPA",
            "local_instrument_code": "INST",
            "local_instrument_proprietary": "LIP",
            "category_purpose_code": "SALA",
        },
        "requested_execution_date": "2026-01-05",
        "requested_execution_datetime": "2026-01-05T09:00:00",
        "debtor_name": "Debtor",
        "debtor_address": _address("debtor"),
        "debtor": _party("debtor"),
        "debtor_account": _account("debtor_account"),
        "debtor_account_IBAN": "debtor_account-IBAN",
        "debtor_agent": _agent("debtor_agent"),
        "debtor_agent_BIC": "debtor_agent-BIC",
        "ultimate_debtor_name": "Ultimate Debtor",
        "charge_bearer": "DEBT",
        "transactions": [
            _full_transaction("P-1", "SCOR"),
            _full_transaction("P-2", "OTHER"),
        ],
    }


def _minimal_row() -> dict[str, Any]:
    return {
        "id": "MSG-2",
        "date": "2026-01-02T03:04:05",
        "initiator_name": "Initiator",
        "payment_id": "P-9",
        "debtor_name": "Debtor",
        "requested_execution_date": "2026-01-05",
        "debtor_account_IBAN": "DE89370400440532013000",
        "debtor_agent_BIC": "DEUTDEFF",
        "payment_amount": "1.00",
        "currency": "EUR",
        "creditor_name": "Creditor",
        "creditor_account_IBAN": "FR1420041010050500013M02606",
        "creditor_agent_BIC": "BNPAFRPP",
    }


def test_a_row_without_optional_columns_gets_the_defaults() -> None:
    context = _prepare_xml_data_v09_to_v12([_minimal_row(), _minimal_row()])
    transaction = context["transactions"][0]
    assert context["nb_of_txs"] == 2
    assert context["payment_nb_of_txs"] == 2
    assert context["ctrl_sum"] == ""
    assert context["payment_information_id"] == "P-9"
    assert context["payment_method"] == "TRF"
    assert context["charge_bearer"] == "SLEV"
    assert context["batch_booking"] is None
    assert context["payment_type"] is None
    assert context["initiator_address"] is None
    assert context["debtor_address"] is None
    assert context["debtor_agent"]["address"] is None
    assert transaction["payment_currency"] == "EUR"
    assert transaction["charge_bearer"] == "SLEV"
    assert transaction["regulatory"] is None
    assert transaction["creditor_address"] is None
    assert transaction["remittance_information"] == ""
    assert transaction["supplementary_data"] == ""
    assert transaction["creditor_reference_type"] == ""
    assert transaction["creditor_reference_is_code"] is False


@pytest.mark.parametrize(
    "field",
    [
        "instruction_priority",
        "service_level_code",
        "local_instrument_code",
        "local_instrument_proprietary",
        "category_purpose_code",
    ],
)
def test_one_payment_type_column_is_enough(field: str) -> None:
    row = {**_minimal_row(), field: "X"}
    payment_type = _prepare_xml_data_v09_to_v12([row])["payment_type"]
    assert payment_type is not None
    assert payment_type[field] == "X"


@pytest.mark.parametrize("field", ["indicator", "country", "code", "info"])
def test_one_regulatory_column_is_enough(field: str) -> None:
    row = {**_minimal_row(), f"regulatory_reporting_{field}": "X"}
    transaction = _prepare_xml_data_v09_to_v12([row])["transactions"][0]
    assert transaction["regulatory"] is not None
    assert transaction["regulatory"][field] == "X"


@pytest.mark.parametrize(
    "code", ["DISP", "FXDR", "PUOR", "RADM", "RPIN", "SCOR"]
)
def test_creditor_reference_codes_render_as_codes(code: str) -> None:
    row = {**_minimal_row(), "creditor_reference_type": code}
    transaction = _prepare_xml_data_v09_to_v12([row])["transactions"][0]
    assert transaction["creditor_reference_is_code"] is True


def test_missing_columns_are_reported_together() -> None:
    row = {"payment_amount": "", "unrelated": "x"}
    with pytest.raises(PaymentValidationError) as caught:
        _prepare_xml_data_v09_to_v12([row, {"payment_id": "P"}])
    assert str(caught.value) == (
        "Missing required fields for pain.001.001.09: "
        "id, date, initiator_name, payment_id, debtor_name, "
        "requested_execution_date (or requested_execution_datetime), "
        "debtor_account_IBAN (or debtor_account_number), "
        "debtor_agent_BIC (or debtor_agent_member_id); "
        "row 1: payment_id, payment_amount, creditor_name, "
        "creditor_account_IBAN (or creditor_account_number), "
        "creditor_agent_BIC (or creditor_agent_member_id), "
        "currency (or payment_currency); "
        "row 2: payment_amount, creditor_name, "
        "creditor_account_IBAN (or creditor_account_number), "
        "creditor_agent_BIC (or creditor_agent_member_id), "
        "currency (or payment_currency). "
        f"Provide them in one call - {_ALIAS_HINT}."
    )
    assert caught.value.field == "records"


def test_the_alternative_columns_satisfy_the_gate() -> None:
    row = _minimal_row()
    for key in (
        "requested_execution_date",
        "debtor_account_IBAN",
        "debtor_agent_BIC",
        "creditor_account_IBAN",
        "creditor_agent_BIC",
        "currency",
    ):
        del row[key]
    row.update(
        requested_execution_datetime="2026-01-05T09:00:00",
        debtor_account_number="123",
        debtor_agent_member_id="M1",
        creditor_account_number="456",
        creditor_agent_member_id="M2",
        payment_currency="USD",
    )
    context = _prepare_xml_data_v09_to_v12([row])
    assert context["transactions"][0]["payment_currency"] == "USD"


def test_the_shared_context_skips_the_gate() -> None:
    row = {
        "id": "M",
        "date": "D",
        "initiator_name": "I",
        "payment_id": "P",
        "debtor_name": "N",
        "payment_amount": "1.00",
        "creditor_name": "C",
    }
    with pytest.raises(PaymentValidationError):
        _prepare_xml_data_v09_to_v12([row])
    assert _prepare_xml_data_v09_to_v12([row], gate=False)["id"] == "M"


def test_missing_lists_blank_and_absent_fields_in_order() -> None:
    row = {"a": " ", "b": "x", "c": None, "d": 0}
    assert _missing(row, ["a", "b", "c", "d", "e"]) == ["a", "c", "e"]


def test_one_of_missing_names_each_unsatisfied_group() -> None:
    row = {"a": "x", "c": " "}
    groups = [("a", "b"), ("c", "d", "e"), ("f", "a")]
    assert _one_of_missing(row, groups) == ["c (or d, e)"]


def test_require_fields_checks_currency_only_when_asked() -> None:
    _require_fields([{"x": "1"}], "T", ["x"], ["x"])
    with pytest.raises(PaymentValidationError) as caught:
        _require_fields([{"x": "1"}], "T", ["x"], ["x"], True)
    assert "row 1: currency (or payment_currency)" in str(caught.value)


def test_require_fields_reports_header_one_of_only_once() -> None:
    with pytest.raises(PaymentValidationError) as caught:
        _require_fields(
            [{"x": "1"}, {"x": "2"}],
            "T",
            [],
            [],
            header_one_of=[("a", "b")],
        )
    assert str(caught.value).startswith(
        "Missing required fields for T: a (or b). Provide"
    )


@pytest.mark.parametrize(
    ("value", "expected"),
    [
        (None, None),
        ("", None),
        ("  ", None),
        (True, "true"),
        (False, "false"),
        (" TRUE ", "true"),
        ("1", "true"),
        ("Yes", "true"),
        ("no", "false"),
        (0, "false"),
        (1, "true"),
    ],
)
def test_boolean_columns(value: Any, expected: str | None) -> None:
    assert _boolean({"k": value}, "k") == expected


def test_an_unknown_message_type_names_itself() -> None:
    with pytest.raises(ValueError) as caught:
        get_message_definition("pain.001.001.99")
    assert str(caught.value) == "Invalid XML message type: pain.001.001.99"
    assert isinstance(caught.value.__cause__, KeyError)
