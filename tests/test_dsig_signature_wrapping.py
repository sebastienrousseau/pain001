# Copyright (C) 2023-2026 Pain001. All rights reserved.
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Content added inside ``ds:Signature`` is refused, not verified.

The enveloped transform removes the whole Signature before the digest,
so nothing inside it is signed over. A ``ds:Object`` or a foreign
element placed there by someone without the key would otherwise ride
along in a file reported as valid, and pain001's own readers, which
search the document, would return it in place of the signed content.
"""

from __future__ import annotations

import datetime
from pathlib import Path
from typing import Any

import pytest
from click.testing import CliRunner
from cryptography import x509
from cryptography.hazmat.primitives import hashes, serialization
from cryptography.x509.oid import NameOID
from lxml import etree

from pain001.cli.cli import cli
from pain001.security.dsig import sign_xml_document, verify_signature
from tests.test_dsig_verify import _RSA, DS, _pem, _private_pem, _sign

P002_NS = "urn:iso:std:iso:20022:tech:xsd:pain.002.001.10"
CAMT_NS = "urn:iso:std:iso:20022:tech:xsd:camt.053.001.08"
DSIG11_NS = "http://www.w3.org/2009/xmldsig11#"


def _cert() -> bytes:
    """A self-signed certificate for the RSA test key."""
    name = x509.Name([x509.NameAttribute(NameOID.COMMON_NAME, "Bank")])
    now = datetime.datetime.now(datetime.UTC)
    return (
        x509.CertificateBuilder()
        .subject_name(name)
        .issuer_name(name)
        .public_key(_RSA.public_key())
        .serial_number(7)
        .not_valid_before(now - datetime.timedelta(days=1))
        .not_valid_after(now + datetime.timedelta(days=1))
        .sign(_RSA, hashes.SHA256())
        .public_bytes(serialization.Encoding.PEM)
    )


CERT = _cert()


def _report(status: str) -> str:
    """A pain.002 status report body with one transaction."""
    return (
        "<CstmrPmtStsRpt>"
        "<GrpHdr><MsgId>STS-1</MsgId>"
        "<CreDtTm>2026-12-03T06:00:00</CreDtTm></GrpHdr>"
        "<OrgnlGrpInfAndSts><OrgnlMsgId>MSG-1</OrgnlMsgId>"
        "<OrgnlMsgNmId>pain.001.001.09</OrgnlMsgNmId>"
        f"<GrpSts>{status}</GrpSts></OrgnlGrpInfAndSts>"
        "<OrgnlPmtInfAndSts><OrgnlPmtInfId>PMT-1</OrgnlPmtInfId>"
        f"<PmtInfSts>{status}</PmtInfSts>"
        "<TxInfAndSts><OrgnlEndToEndId>E2E-1</OrgnlEndToEndId>"
        f"<TxSts>{status}</TxSts></TxInfAndSts>"
        "</OrgnlPmtInfAndSts></CstmrPmtStsRpt>"
    )


def _statement(ident: str, amount: str) -> str:
    """A camt.053 statement with one credit entry."""
    return (
        f"<Stmt><Id>{ident}</Id><Acct><Id>"
        "<IBAN>DE89370400440532013000</IBAN></Id><Ccy>EUR</Ccy></Acct>"
        f'<Ntry><Amt Ccy="EUR">{amount}</Amt><CdtDbtInd>CRDT</CdtDbtInd>'
        "</Ntry></Stmt>"
    )


P002_DOC = f'<Document xmlns="{P002_NS}">{_report("RJCT")}</Document>'
CAMT_DOC = (
    f'<Document xmlns="{CAMT_NS}"><BkToCstmrStmt>'
    "<GrpHdr><MsgId>STMT-1</MsgId>"
    "<CreDtTm>2026-12-03T06:00:00</CreDtTm></GrpHdr>"
    f"{_statement('SIGNED', '100.00')}</BkToCstmrStmt></Document>"
)


def _added(xml: str, namespace: str) -> Any:
    """``xml`` as an element in ``namespace``, as an attacker writes it."""
    return etree.fromstring(
        xml.replace(">", f' xmlns="{namespace}">', 1).encode()
    )


def _signed_by_pain001(document: str) -> bytes:
    """``document`` signed by pain001's own signer with ``CERT``."""
    return sign_xml_document(document, _private_pem(_RSA), CERT).encode()


def _tamper(signed: bytes, added: Any, *, in_object: bool) -> bytes:
    """Append ``added`` inside the Signature and move it to the root's start.

    No key is used: this is the edit a party on the file's path can make.
    """
    root = etree.fromstring(signed)
    sig = root.find(f".//{{{DS}}}Signature")
    sig.getparent().remove(sig)
    holder = sig
    if in_object:
        holder = etree.SubElement(sig, f"{{{DS}}}Object")
    holder.append(added)
    root.insert(0, sig)
    return bytes(etree.tostring(root))


def _verdict(data: bytes, **trust: Any) -> Any:
    """The report for ``data``, against ``CERT`` unless told otherwise."""
    return verify_signature(data, **(trust or {"trust_anchor": CERT}))


@pytest.mark.parametrize("in_object", [True, False])
@pytest.mark.parametrize(
    "trust", [{"trust_anchor": CERT}, {"trust_embedded_cert": True}]
)
def test_a_pain002_report_added_inside_the_signature_is_refused(
    in_object: bool, trust: dict[str, Any]
) -> None:
    """The report's reproducer: signed RJCT, added ACCP, now invalid."""
    signed = _signed_by_pain001(P002_DOC)
    assert _verdict(signed, **trust).valid is True
    tampered = _tamper(
        signed, _added(_report("ACCP"), P002_NS), in_object=in_object
    )
    report = _verdict(tampered, **trust)
    assert report.valid is False
    expected = "<Object>" if in_object else "<CstmrPmtStsRpt>"
    assert report.reason == (
        f"the <Signature> holds {expected}, which the signature does not "
        "cover: pain001 verifies a Signature that holds only SignedInfo, "
        "SignatureValue and KeyInfo"
    )


def test_a_camt053_statement_added_inside_the_signature_is_refused() -> None:
    """A shadow statement in a ds:Object no longer verifies."""
    signed = _signed_by_pain001(CAMT_DOC)
    assert _verdict(signed).valid is True
    added = _added(_statement("ADDED", "250000.00"), CAMT_NS)
    assert _verdict(_tamper(signed, added, in_object=True)).valid is False


def test_the_cli_refuses_the_tampered_report(tmp_path: Path) -> None:
    """``pain001 verify-signature --cert`` now exits non-zero for it."""
    tampered = _tamper(
        _signed_by_pain001(P002_DOC),
        _added(_report("ACCP"), P002_NS),
        in_object=True,
    )
    (tmp_path / "report.xml").write_bytes(tampered)
    (tmp_path / "cert.pem").write_bytes(CERT)
    result = CliRunner().invoke(
        cli,
        [
            "verify-signature",
            str(tmp_path / "report.xml"),
            "--cert",
            str(tmp_path / "cert.pem"),
        ],
    )
    assert result.exit_code != 0
    assert "does not cover" in result.output


def test_a_foreign_element_inside_keyinfo_is_refused() -> None:
    """KeyInfo is not signed either: a message element there is refused."""
    root = etree.fromstring(_signed_by_pain001(P002_DOC))
    key_info = root.find(f".//{{{DS}}}KeyInfo")
    key_info.append(_added(_report("ACCP"), P002_NS))
    report = _verdict(bytes(etree.tostring(root)))
    assert report.valid is False
    assert report.reason == (
        "the <Signature> holds an element outside the XML-DSig namespaces "
        f"({{{P002_NS}}}CstmrPmtStsRpt), which the signature does not cover"
    )


def test_xmldsig11_and_exclusive_c14n_syntax_are_allowed() -> None:
    """Signature syntax from the allowed namespaces still verifies.

    A dsig11 element in KeyInfo and an ``InclusiveNamespaces`` in the
    reference's transform are what a specification-following signer
    may write.
    """
    signed = _sign(prefixes=["p"])
    root = etree.fromstring(signed)
    etree.SubElement(
        root.find(f".//{{{DS}}}Signature"), f"{{{DS}}}KeyInfo"
    ).append(etree.Element(f"{{{DSIG11_NS}}}KeyInfoReference"))
    assert _verdict(bytes(etree.tostring(root)), trust_anchor=_pem(_RSA)).valid


def test_pain001_signed_documents_still_verify() -> None:
    """Both message types, signed by pain001, verify as before."""
    for document in (P002_DOC, CAMT_DOC):
        report = _verdict(_signed_by_pain001(document))
        assert report.valid is True
        assert report.reason is None


def test_comments_and_processing_instructions_are_not_elements() -> None:
    """Non-element nodes inside the Signature are not refused."""
    root = etree.fromstring(_signed_by_pain001(P002_DOC))
    sig = root.find(f".//{{{DS}}}Signature")
    sig.append(etree.Comment(" relayed "))
    sig.append(etree.ProcessingInstruction("relay", "id=1"))
    assert _verdict(bytes(etree.tostring(root))).valid is True
