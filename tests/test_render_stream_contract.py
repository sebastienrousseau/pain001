# Copyright (C) 2023-2026 Pain001. All rights reserved.
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""Streamed rendering, its span and the schema-path guard, pinned exactly.

The weekly mutation run left alive a ``render_chunks`` whose event was
renamed, lost its message type or misreported its duration, a span
attribute under the wrong key, and a ``prepare_render`` that accepted a
schema path that does not exist. Each is checked here with a fixed
clock and recorded calls.
"""

from __future__ import annotations

from collections.abc import Iterator
from pathlib import Path
from types import SimpleNamespace
from typing import Any

import pytest
from jinja2 import Template

from pain001.data.loader import load_payment_data
from pain001.observability import (
    MetricEvent,
    clear_metrics_callbacks,
    register_metrics_callback,
)
from pain001.templates import DEFAULT_TEMPLATE_REGISTRY
from pain001.validation import ladder
from pain001.xml import _render


@pytest.fixture
def events() -> Iterator[list[MetricEvent]]:
    """Collect the metric events emitted during the test."""
    seen: list[MetricEvent] = []
    clear_metrics_callbacks()
    register_metrics_callback(seen.append)
    yield seen
    clear_metrics_callbacks()


def _eleven_items() -> Template:
    return Template("{% for i in r %}{{ i }}{% endfor %}", autoescape=True)


def test_chunks_join_to_the_render_and_report_the_duration(
    monkeypatch: pytest.MonkeyPatch, events: list[MetricEvent]
) -> None:
    ticks = iter([100.0, 102.0])
    monkeypatch.setattr(
        _render, "time", SimpleNamespace(time=lambda: next(ticks))
    )
    template = _eleven_items()
    chunks = list(_render.render_chunks(template, {"r": range(11)}, "T.1"))
    assert "".join(chunks) == template.render(r=range(11))
    rendered = [e for e in events if e.name == "xml_rendered"]
    assert [e.attributes for e in rendered] == [
        {"message_type": "T.1", "duration_ms": 2000}
    ]


def test_chunks_buffer_ten_items_by_default() -> None:
    template = _eleven_items()
    default = list(_render.render_chunks(template, {"r": range(11)}, "T"))
    wider = list(
        _render.render_chunks(template, {"r": range(11)}, "T", buffer_size=11)
    )
    assert len(default) == 2
    assert len(wider) == 1


def test_the_span_names_the_message_type_and_row_count(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    calls: list[dict[str, Any]] = []
    monkeypatch.setattr(
        _render, "set_span_attributes", lambda **kw: calls.append(kw)
    )
    _render._stamp_span("pain.001.001.09", 3)
    assert calls == [
        {"pain001.message_type": "pain.001.001.09", "pain001.row_count": 3}
    ]


def test_a_missing_schema_is_refused_before_rendering(tmp_path: Path) -> None:
    message_type = "pain.001.001.03"
    bundle = DEFAULT_TEMPLATE_REGISTRY.get_template(message_type)
    rows = load_payment_data(str(bundle.example_data_path))
    missing = tmp_path / "absent.xsd"
    with pytest.raises(ValueError) as caught:
        _render.prepare_render(
            rows, message_type, str(bundle.template_path), str(missing)
        )
    assert str(caught.value).startswith("Invalid schema path: ")
    assert (
        str(caught.value) == f"Invalid schema path: {caught.value.__cause__}"
    )
    assert caught.value.__cause__ is not None


def test_the_ladder_checks_identifiers_by_default(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    seen: list[bool] = []

    class _Stop(Exception):
        pass

    def load_batch(source: Any, message_type: str, checks: bool) -> Any:
        seen.append(checks)
        raise _Stop

    monkeypatch.setattr(ladder, "load_batch", load_batch)
    with pytest.raises(_Stop):
        ladder.run_ladder([{}], "pain.001.001.03")
    with pytest.raises(_Stop):
        ladder.run_ladder([{}], "pain.001.001.03", identifier_checks=False)
    assert seen == [True, False]
