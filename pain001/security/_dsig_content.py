# Copyright (C) 2023-2026 Pain001. All rights reserved.
# SPDX-License-Identifier: Apache-2.0 OR MIT
#
# Licensed under either of the Apache License, Version 2.0 or the MIT
# License, at your option. You may not use this file except in
# compliance with one of those licences. Copies are provided in
# LICENSE-APACHE and LICENSE-MIT.
#
# Unless required by applicable law or agreed to in writing, software
# distributed under the Licences is distributed on an "AS IS" BASIS,
# WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or
# implied. See the applicable Licence for the specific language
# governing permissions and limitations.

"""What a verified ``ds:Signature`` may hold.

The enveloped transform removes the whole Signature before the digest,
so nothing inside it is signed over. A ``ds:Object`` or a message
element placed there would ride along in a file reported as valid, and
a reader that searches the document would find it
(GHSA-vgfq-m5h2-hfw5). pain001 therefore verifies a Signature that holds
signature syntax only.
"""

from __future__ import annotations

from typing import Any

XMLDSIG_NS = "http://www.w3.org/2000/09/xmldsig#"
XMLDSIG11_NS = "http://www.w3.org/2009/xmldsig11#"
EXC_C14N_NS = "http://www.w3.org/2001/10/xml-exc-c14n#"

#: Namespaces an element inside ``ds:Signature`` may be in.
_SYNTAX = tuple(f"{{{ns}}}" for ns in (XMLDSIG_NS, XMLDSIG11_NS, EXC_C14N_NS))

#: The children a Signature may have.
_CHILDREN = frozenset(
    f"{{{XMLDSIG_NS}}}{name}"
    for name in ("SignedInfo", "SignatureValue", "KeyInfo")
)


def signature_content_problem(sig: Any) -> str | None:
    """Why ``sig`` holds content the signature does not cover, or None.

    Comments and processing instructions are not elements (their lxml
    ``tag`` is not a string) and are left alone.

    Args:
        sig: The ``ds:Signature`` element.

    Returns:
        The reason, naming the first offending element, or None.
    """
    for child in sig:
        if isinstance(child.tag, str) and child.tag not in _CHILDREN:
            return (
                f"the <Signature> holds <{child.tag.rpartition('}')[2]}>, "
                "which the signature does not cover: pain001 verifies a "
                "Signature that holds only SignedInfo, SignatureValue and "
                "KeyInfo"
            )
    for node in sig.iter():
        if isinstance(node.tag, str) and not node.tag.startswith(_SYNTAX):
            return (
                "the <Signature> holds an element outside the XML-DSig "
                f"namespaces ({node.tag}), which the signature does not "
                "cover"
            )
    return None
