# Copyright (C) 2023-2026 Pain001. All rights reserved.
# SPDX-License-Identifier: Apache-2.0 OR MIT
"""``_register_lazy`` on a standard-library module, inside mutmut's copy.

``tests/test_lazy_imports.py`` is left out of mutation runs because it
imports pain001's own modules, which inside mutmut's working copy are
trampolines. These tests load standard-library modules instead, so
they behave the same in the copy and pin what ``_register_lazy``
registers and when the module's code runs.
"""

from __future__ import annotations

import importlib.util
import sys
import types
from collections.abc import Iterator

import pytest

from pain001 import _lazy

_CANDIDATES = ("colorsys", "netrc", "sched", "tabnanny", "wave", "chunk")


@pytest.fixture
def module_name() -> Iterator[str]:
    """A standard-library module nothing has imported yet, dropped after."""
    name = next(
        (n for n in _CANDIDATES if n not in sys.modules),
        None,
    )
    if name is None or importlib.util.find_spec(name) is None:
        pytest.skip("no unimported standard-library module left")
    yield name
    sys.modules.pop(name, None)
    _lazy._CREATED.pop(name, None)


def test_the_module_is_registered_before_its_code_runs(
    module_name: str,
) -> None:
    with _lazy._LOCK:
        module = _lazy._register_lazy(module_name)
    # type() does not go through the module's __getattribute__, so it
    # sees the lazy class before anything has run the module's code.
    assert type(module) is not types.ModuleType
    assert sys.modules[module_name] is module
    assert _lazy._CREATED[module_name] is module
    # The first attribute access runs the module's code.
    assert module.__name__ == module_name
    assert type(module) is types.ModuleType
    assert module.__file__.endswith(f"{module_name}.py")


def test_lazy_module_hands_out_the_registered_module(module_name: str) -> None:
    first = _lazy.lazy_module(module_name)
    assert _lazy.lazy_module(module_name) is first
    assert importlib.import_module(module_name) is first


def test_a_missing_module_names_itself() -> None:
    name = "pain001_no_such_module_for_tests"
    with _lazy._LOCK, pytest.raises(ModuleNotFoundError) as caught:
        _lazy._register_lazy(name)
    assert str(caught.value) == f"No module named {name!r}"
    assert caught.value.name == name
    assert name not in sys.modules
    assert name not in _lazy._CREATED


def test_a_module_without_a_loader_is_refused(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    spec = importlib.util.spec_from_loader("pain001_loaderless", loader=None)
    monkeypatch.setattr(importlib.util, "find_spec", lambda name: spec)
    with _lazy._LOCK, pytest.raises(ModuleNotFoundError) as caught:
        _lazy._register_lazy("pain001_loaderless")
    assert caught.value.name == "pain001_loaderless"
    assert "pain001_loaderless" not in sys.modules
