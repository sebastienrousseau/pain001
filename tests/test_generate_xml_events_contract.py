# Copyright (C) 2023-2026 Pain001. All rights reserved.
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""What ``generate_xml`` and ``stream_xml_to_file`` report, pinned whole.

Their ``xml_generated`` event, their log line and the arguments they
hand to the publishing helpers were only ever observed in part, so the
weekly mutation run left a renamed event, a dropped attribute, a log
line without its path and a lost ``stacklevel`` alive. These tests
record each call and compare it exactly.
"""

from __future__ import annotations

import logging
import os
from collections.abc import Iterator
from pathlib import Path
from typing import Any

import pytest

from pain001.data.loader import load_payment_data
from pain001.observability import (
    MetricEvent,
    clear_metrics_callbacks,
    register_metrics_callback,
)
from pain001.templates import DEFAULT_TEMPLATE_REGISTRY
from pain001.xml import generate_xml as module

_TYPE = "pain.001.001.03"


@pytest.fixture
def events() -> Iterator[list[MetricEvent]]:
    """Collect the metric events emitted during the test."""
    seen: list[MetricEvent] = []
    clear_metrics_callbacks()
    register_metrics_callback(seen.append)
    yield seen
    clear_metrics_callbacks()


def _inputs() -> tuple[list[dict[str, Any]], str, str]:
    bundle = DEFAULT_TEMPLATE_REGISTRY.get_template(_TYPE)
    rows = load_payment_data(str(bundle.example_data_path))
    return rows, str(bundle.template_path), str(bundle.xsd_path)


def _generated(events: list[MetricEvent]) -> list[dict[str, Any]]:
    return [e.attributes for e in events if e.name == "xml_generated"]


def _spy(
    monkeypatch: pytest.MonkeyPatch, name: str
) -> list[tuple[tuple[Any, ...], dict[str, Any]]]:
    calls: list[tuple[tuple[Any, ...], dict[str, Any]]] = []
    real = getattr(module, name)

    def spy(*args: Any, **kwargs: Any) -> Any:
        calls.append((args, kwargs))
        return real(*args, **kwargs)

    monkeypatch.setattr(module, name, spy)
    return calls


def test_streaming_reports_the_file_it_wrote(
    tmp_path: Path,
    events: list[MetricEvent],
    caplog: pytest.LogCaptureFixture,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    checks = _spy(monkeypatch, "xsd_check")
    rows, template, xsd = _inputs()
    with caplog.at_level(logging.INFO, logger=module.logger.name):
        path = module.stream_xml_to_file(
            rows,
            _TYPE,
            template,
            str(tmp_path / "out.xml"),
            xsd_schema_path=xsd,
        )
    size = os.path.getsize(path)
    assert _generated(events) == [
        {
            "message_type": _TYPE,
            "output_path": str(path),
            "file_size_bytes": size,
            "streaming": True,
        }
    ]
    assert [
        r.getMessage() for r in caplog.records if r.name == module.logger.name
    ] == [f"XML file streamed to {path} ({size} bytes)"]
    assert [args[1] for args, _ in checks] == [_TYPE]


def test_streaming_passes_its_buffer_size_on(
    tmp_path: Path, monkeypatch: pytest.MonkeyPatch
) -> None:
    calls = _spy(monkeypatch, "stream_xml_chunks")
    rows, template, xsd = _inputs()
    module.stream_xml_to_file(
        rows, _TYPE, template, str(tmp_path / "a.xml"), xsd_schema_path=xsd
    )
    module.stream_xml_to_file(
        rows,
        _TYPE,
        template,
        str(tmp_path / "b.xml"),
        buffer_size=3,
        xsd_schema_path=xsd,
    )
    assert [kwargs["buffer_size"] for _, kwargs in calls] == [10, 3]


@pytest.mark.parametrize("to_file", [True, False])
def test_writing_reports_the_file_it_wrote(
    to_file: bool,
    tmp_path: Path,
    events: list[MetricEvent],
    caplog: pytest.LogCaptureFixture,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    monkeypatch.setattr(module, "_renders_to_file", lambda w, r: to_file)
    resolved = _spy(monkeypatch, "resolve_output_path")
    rendered = _spy(monkeypatch, "render_to_file")
    rows, template, xsd = _inputs()
    with caplog.at_level(logging.INFO, logger=module.logger.name):
        path = module.generate_xml(
            rows, _TYPE, template, xsd, output_path=str(tmp_path / "out.xml")
        )
    assert _generated(events) == [
        {
            "message_type": _TYPE,
            "output_path": str(path),
            "file_size_bytes": os.path.getsize(path),
        }
    ]
    assert [
        r.getMessage() for r in caplog.records if r.name == module.logger.name
    ] == [f"XML file created at {path}"]
    assert [kwargs for _, kwargs in resolved] == [
        {"stacklevel": module._CALLER}
    ]
    assert [args[1] for args, _ in rendered] == ([_TYPE] if to_file else [])
