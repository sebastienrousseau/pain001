# Copyright (C) 2023-2026 Pain001. All rights reserved.
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""The serialised prefixes ``register_namespaces`` sets, compared whole.

``tests/test_xml_namespaces.py`` checks that the namespace URI appears
in the output, which it does under any prefix (``ns0`` included), so
the weekly mutation run left a wrong URI or prefix alive. These compare
the serialised element exactly.
"""

from __future__ import annotations

import xml.etree.ElementTree as et  # nosec B405 - serialises a built element

import pytest

from pain001.xml.register_namespaces import register_namespaces

_XSI = "http://www.w3.org/2001/XMLSchema-instance"


@pytest.mark.parametrize(
    "message_type", ["pain.001.001.03", "pain.001.001.09", "pain.008.001.02"]
)
def test_the_message_namespace_is_the_default_and_xsi_is_named(
    message_type: str,
) -> None:
    register_namespaces(message_type)
    namespace = f"urn:iso:std:iso:20022:tech:xsd:{message_type}"
    root = et.Element(f"{{{namespace}}}Document")
    root.set(f"{{{_XSI}}}schemaLocation", "here")
    assert et.tostring(root, encoding="unicode") == (
        f'<Document xmlns="{namespace}" xmlns:xsi="{_XSI}" '
        'xsi:schemaLocation="here" />'
    )
