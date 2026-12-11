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

"""Pain001 MCP server (stdio transport).

Tools, resources, and prompts are thin adapters over the existing core
functions. Unlike the REST API, the MCP tools take **inline data**
(a list of payment-row dicts) and return XML as a string, because an MCP
client does not share the server's filesystem.

Run it with::

    pain001-mcp-builtin
"""

import csv
import io
from typing import Annotated, Any

from mcp.server.mcpserver import MCPServer
from mcp.server.mcpserver.exceptions import ResourceNotFoundError, ToolError
from mcp.types import ToolAnnotations
from pydantic import Field

from pain001 import __version__, generate_xml_string, validate_scheme
from pain001.constants import TEMPLATES_DIR, valid_xml_types
from pain001.exceptions import Pain001Error
from pain001.validation.corrections import (
    suggest_record_fix as _suggest_record_fix,
)
from pain001.validation.schema_validator import SchemaValidator
from pain001.validation.schemes import PROFILES


class McpInputError(ToolError, ValueError):
    """Actionable MCP tool input error that also satisfies ValueError callers."""


class McpResourceError(ResourceNotFoundError, ValueError):
    """Unknown MCP resource error that also satisfies ValueError callers."""


_PURE_READ = ToolAnnotations(
    read_only_hint=True,
    destructive_hint=False,
    idempotent_hint=True,
    open_world_hint=False,
)

_SUPPORTED_TYPES: list[str] = sorted(valid_xml_types)
_SUPPORTED_PROFILES: list[str] = sorted(PROFILES)

_MessageType = Annotated[
    str,
    Field(
        description=(
            "Supported ISO 20022 message type identifier "
            "(call list_supported_versions for valid values)."
        ),
        examples=["pain.001.001.03"],
        json_schema_extra={"enum": _SUPPORTED_TYPES},
    ),
]
_Rows = Annotated[
    list[dict[str, Any]],
    Field(
        description=(
            "Inline payment transaction records as dictionaries matching "
            "the message type columns from inspect_template."
        ),
        examples=[[{"id": "MSG-1", "date": "2026-09-18T09:00:00"}]],
    ),
]
_Profile = Annotated[
    str,
    Field(
        description=(
            "Payment scheme rulebook profile name or comma-separated list "
            "(for example 'sepa-sct')."
        ),
        examples=["sepa-sct"],
        json_schema_extra={"enum": _SUPPORTED_PROFILES},
    ),
]
_Record = Annotated[
    dict[str, Any],
    Field(
        description=(
            "Single payment record dictionary to inspect for safe "
            "non-financial character or length patches."
        ),
        examples=[{"remittance_information": "Invoice 1"}],
    ),
]
_ValidationError = Annotated[
    dict[str, Any],
    Field(
        description=(
            "Structured validation error dictionary containing field and "
            "rule keys."
        ),
        examples=[{"field": "remittance_information", "rule": "CHARSET"}],
    ),
]

mcp = MCPServer("pain001", version=__version__)


def _require_message_type(message_type: str) -> None:
    """Reject an unsupported tool message type with actionable guidance.

    Args:
        message_type: The ISO 20022 message type to check.

    Raises:
        McpInputError: If the message type is not supported.
    """
    if message_type not in valid_xml_types:
        supported = ", ".join(valid_xml_types)
        raise McpInputError(
            f"Unsupported message_type '{message_type}'. "
            f"Call list_supported_versions and specify one of: {supported}."
        )


def _require_resource_message_type(message_type: str) -> None:
    """Reject an unsupported resource message type.

    Args:
        message_type: The ISO 20022 message type to check.

    Raises:
        McpResourceError: If the message type is not supported.
    """
    if message_type not in valid_xml_types:
        supported = ", ".join(valid_xml_types)
        raise McpResourceError(
            f"Unsupported message_type '{message_type}'. "
            f"Supported: {supported}."
        )


def _bundled_paths(message_type: str) -> tuple[str, str]:
    """Return the bundled (template, xsd) paths for a message type.

    Args:
        message_type: The ISO 20022 message type.

    Returns:
        A tuple of ``(template_path, xsd_path)``.
    """
    base = TEMPLATES_DIR / message_type
    return str(base / "template.xml"), str(base / f"{message_type}.xsd")


@mcp.tool(
    title="List supported ISO 20022 versions",
    description="List every bundled ISO 20022 pain.001 and pain.008 message type.",
    annotations=_PURE_READ,
)
def list_supported_versions() -> list[str]:
    """List every ISO 20022 message type Pain001 can generate.

    Returns:
        The supported message type identifiers.
    """
    return list(valid_xml_types)


@mcp.tool(
    title="Inspect message template columns",
    description="Return the payment-row column names expected by an ISO 20022 message type.",
    annotations=_PURE_READ,
)
def inspect_template(message_type: _MessageType) -> dict[str, Any]:
    """Return the payment-row columns a message type expects.

    Args:
        message_type: The ISO 20022 message type (e.g. ``pain.001.001.03``).

    Returns:
        A dict with the message type and its required column names.
    """
    _require_message_type(message_type)
    sample = TEMPLATES_DIR / message_type / "template.csv"
    reader = csv.reader(io.StringIO(sample.read_text(encoding="utf-8")))
    columns = next(reader, [])
    return {"message_type": message_type, "columns": columns}


@mcp.tool(
    title="Generate validated ISO 20022 XML",
    description="Generate XSD-validated ISO 20022 XML from inline payment record dicts.",
    annotations=_PURE_READ,
)
def generate_payment_file(message_type: _MessageType, rows: _Rows) -> str:
    """Generate validated ISO 20022 XML from inline payment rows.

    Args:
        message_type: The ISO 20022 message type to generate.
        rows: Payment rows as a list of dicts (one per transaction).

    Returns:
        The validated XML document as a string.

    Raises:
        McpInputError: If the message type is unsupported or rows fail validation.
    """
    _require_message_type(message_type)
    if not rows:
        raise McpInputError(
            "rows must contain at least one payment record; "
            f"call inspect_template('{message_type}') for required columns."
        )
    template, xsd = _bundled_paths(message_type)
    try:
        return generate_xml_string(rows, message_type, template, xsd)
    except (Pain001Error, ValueError) as err:
        raise McpInputError(
            f"Invalid rows for message_type '{message_type}': {err}. "
            "Call validate_payment_data and inspect_template to check required fields."
        ) from err


@mcp.tool(
    title="Validate payment rows against schema",
    description="Dry-run validate inline payment rows against an ISO 20022 message schema.",
    annotations=_PURE_READ,
)
def validate_payment_data(
    message_type: _MessageType, rows: _Rows
) -> dict[str, Any]:
    """Validate payment rows against the message type's schema (dry run).

    Args:
        message_type: The ISO 20022 message type.
        rows: Payment rows as a list of dicts.

    Returns:
        A dict with ``is_valid``, ``total_rows``, ``valid_rows``, and a
        list of ``errors`` (field, message).
    """
    _require_message_type(message_type)
    validator = SchemaValidator(message_type)
    total, valid, errors = validator.validate_batch(rows)
    flattened = [
        {"row": index, "field": err.path, "message": err.message}
        for index, row_errors in errors
        for err in row_errors
    ]
    return {
        "is_valid": not flattened,
        "total_rows": total,
        "valid_rows": valid,
        "errors": flattened,
    }


@mcp.tool(
    title="Validate payment rows against scheme rulebook",
    description="Validate inline payment rows against SEPA or domestic rail rulebooks.",
    annotations=_PURE_READ,
)
def validate_payment_scheme(
    rows: _Rows, profile: _Profile = "sepa-sct"
) -> dict[str, Any]:
    """Validate rows against a payment-scheme rulebook (e.g. SEPA).

    Args:
        rows: Payment rows as a list of dicts.
        profile: The scheme profile name (``sepa-sct``, ``sepa-sdd``,
            ``sepa-b2b``, ``sepa-inst``, ``xborder-ct``, or
            ``anti-duplicate``), or several comma-separated.

    Returns:
        A dict with ``profile``, ``is_valid``, and structured
        ``violations`` (rule, message, field, remediation).

    Raises:
        McpInputError: For an unknown scheme profile.
    """
    try:
        result = validate_scheme(rows, profile)
    except ValueError as err:
        allowed = ", ".join(_SUPPORTED_PROFILES)
        raise McpInputError(
            f"Unknown profile '{profile}': {err}. Allowed values: {allowed}."
        ) from err
    return {
        "profile": result.profile,
        "is_valid": result.is_valid,
        "violations": [v.as_dict() for v in result.violations],
    }


@mcp.tool(
    title="Suggest review-only record fixes",
    description="Suggest deterministic review-only patches for non-financial record fields.",
    annotations=_PURE_READ,
)
def suggest_record_fix(
    record: _Record,
    validation_error: _ValidationError,
    message_type: _MessageType = "pain.001.001.03",
) -> dict[str, Any]:
    """Suggest deterministic, review-only patches to non-financial fields.

    Args:
        record: One payment record, which is never mutated.
        validation_error: A structured error with field and rule keys.
        message_type: Bundled schema used for authoritative field limits.

    Returns:
        Candidate patches, or a structured cannot_autofix reason.
    """
    _require_message_type(message_type)
    return _suggest_record_fix(record, validation_error, message_type)


@mcp.resource(
    "pain001://schema/{message_type}",
    title="ISO 20022 XSD schema",
    description="Official ISO 20022 XSD schema text for a bundled pain message type.",
)
def schema_resource(message_type: str) -> str:
    """Return the official XSD schema text for a message type.

    Args:
        message_type: The ISO 20022 message type.

    Returns:
        The XSD schema contents.
    """
    _require_resource_message_type(message_type)
    xsd = TEMPLATES_DIR / message_type / f"{message_type}.xsd"
    return xsd.read_text(encoding="utf-8")


@mcp.prompt(
    title="Build a compliant payment batch",
    description="Guided workflow prompt for assembling and validating a payment batch.",
)
def build_payment_batch(
    message_type: _MessageType = "pain.001.001.03",
) -> str:
    """Guided prompt for assembling a compliant payment batch.

    Args:
        message_type: The target ISO 20022 message type.

    Returns:
        A prompt string instructing the model how to proceed.
    """
    return (
        f"Help me build a compliant {message_type} batch. First call "
        f"inspect_template('{message_type}') for the required columns, "
        "collect one dict per payment with those fields, validate them "
        "with validate_payment_data (and validate_payment_scheme for "
        "SEPA), then call generate_payment_file to produce the XML."
    )


def main() -> None:  # pragma: no cover - process entry point
    """Run the Pain001 MCP server over stdio."""
    mcp.run()


if __name__ == "__main__":  # pragma: no cover - script entry point
    main()
