# Copyright (C) 2023-2026 Pain001. All rights reserved.
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""The libxml2 pre-check's parser settings, observed through its answers.

``_declared_dtd`` reads only up to the root's start tag, so a file that
breaks later is left to the schema pass; it reports a broken prolog in
libxml2's own words. The streaming validator keeps libxml2's resource
limits, so a text node past them is refused rather than parsed. The
weekly mutation run left each of these unchecked.
"""

from __future__ import annotations

import re
from pathlib import Path

import pytest

from pain001.data.loader import load_payment_data
from pain001.templates import DEFAULT_TEMPLATE_REGISTRY
from pain001.xml import validate_via_xsd
from pain001.xml.generate_xml import generate_xml_string

pytestmark = pytest.mark.skipif(
    not validate_via_xsd._LXML_AVAILABLE, reason="lxml is not installed"
)


def test_the_dtd_check_stops_at_the_root_start_tag(tmp_path: Path) -> None:
    truncated = tmp_path / "truncated.xml"
    truncated.write_text("<Document><CstmrCdtTrfInitn>", encoding="utf-8")
    assert validate_via_xsd._declared_dtd(str(truncated)) is None


def test_the_dtd_check_reports_a_broken_prolog(tmp_path: Path) -> None:
    broken = tmp_path / "broken.xml"
    broken.write_text("not xml", encoding="utf-8")
    assert validate_via_xsd._declared_dtd(str(broken)) == (
        "Start tag expected, '<' not found, line 1, column 1"
    )


def test_a_text_node_past_libxml2_limits_is_refused(tmp_path: Path) -> None:
    message_type = "pain.001.001.03"
    bundle = DEFAULT_TEMPLATE_REGISTRY.get_template(message_type)
    xml = generate_xml_string(
        load_payment_data(str(bundle.example_data_path)),
        message_type,
        str(bundle.template_path),
        str(bundle.xsd_path),
    )
    huge = re.sub(
        r"<Nm>[^<]*</Nm>", "<Nm>" + "A" * 10_500_000 + "</Nm>", xml, count=1
    )
    document = tmp_path / "huge.xml"
    document.write_text(huge, encoding="utf-8")
    schema = validate_via_xsd._lxml_file_schema(str(bundle.xsd_path))
    assert schema is not None
    error = validate_via_xsd._lxml_first_file_error(str(document), schema)
    assert error is not None
    assert "Text node too long" in error


_DTD_REFUSAL = "the document declares a DTD (<!DOCTYPE ...>)"


def test_an_external_dtd_is_refused_without_being_loaded(
    tmp_path: Path,
) -> None:
    document = tmp_path / "external.xml"
    document.write_text(
        '<!DOCTYPE Document SYSTEM "absent.dtd"><Document/>', encoding="utf-8"
    )
    assert validate_via_xsd._declared_dtd(str(document)) == _DTD_REFUSAL


def test_the_streaming_check_refuses_a_dtd_first(tmp_path: Path) -> None:
    bundle = DEFAULT_TEMPLATE_REGISTRY.get_template("pain.001.001.03")
    schema = validate_via_xsd._lxml_file_schema(str(bundle.xsd_path))
    assert schema is not None
    document = tmp_path / "internal.xml"
    document.write_text(
        "<!DOCTYPE Document [<!ELEMENT Document ANY>]><Document/>",
        encoding="utf-8",
    )
    assert (
        validate_via_xsd._lxml_first_file_error(str(document), schema)
        == _DTD_REFUSAL
    )
