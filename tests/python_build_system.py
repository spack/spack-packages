# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

import os
import sys
from contextlib import contextmanager
from types import SimpleNamespace

import pytest
from spack_repo.builtin.build_systems import python as python_build_system

from spack.util.executable import Executable


@contextmanager
def ignore_test_part(*args, **kwargs):
    yield


@pytest.mark.parametrize("shared_directory", [False, True])
def test_imports_use_installed_paths(tmp_path, monkeypatch, shared_directory):
    """Import tests must see paths created after the build environment was prepared."""
    purelib = tmp_path / "purelib"
    platlib = purelib if shared_directory else tmp_path / "platlib"
    existing = tmp_path / "existing"
    existing.mkdir()
    (existing / "dependency_for_test.py").write_text("VALUE = 42\n", encoding="utf-8")
    monkeypatch.setenv("PYTHONPATH", str(existing))

    # The install happens after the initial environment has been prepared.
    purelib.mkdir()
    platlib.mkdir(exist_ok=True)
    (purelib / "installed_for_test.py").write_text(
        "from dependency_for_test import VALUE\n", encoding="utf-8"
    )
    if not shared_directory:
        (platlib / "platform_for_test.py").write_text("VALUE = 1\n", encoding="utf-8")

    calls = []

    def run_python(*args, extra_env=None):
        calls.append(extra_env)
        Executable(sys.executable)(*args, extra_env=extra_env)

    module = SimpleNamespace(python=run_python)
    python_package = SimpleNamespace(
        purelib=str(purelib.relative_to(tmp_path)), platlib=str(platlib.relative_to(tmp_path))
    )
    package = SimpleNamespace(
        module=module,
        spec={"python": SimpleNamespace(package=python_package)},
        prefix=str(tmp_path),
        skip_modules=[],
    )
    package.import_modules = python_build_system.PythonExtension.import_modules.fget(package)
    expected_modules = {"installed_for_test"}
    if not shared_directory:
        expected_modules.add("platform_for_test")
    assert set(package.import_modules) == expected_modules
    monkeypatch.setattr(python_build_system, "test_part", ignore_test_part)
    with monkeypatch.context() as context:
        context.chdir(tmp_path)
        python_build_system.PythonExtension.test_imports(package)

    paths = calls[0]["PYTHONPATH"].split(os.pathsep)
    assert paths == list(dict.fromkeys([str(platlib), str(purelib), str(existing)]))


def test_imports_skip_missing_paths(tmp_path, monkeypatch):
    monkeypatch.delenv("PYTHONPATH", raising=False)
    purelib = tmp_path / "purelib"
    purelib.mkdir()
    calls = []
    module = SimpleNamespace(python=lambda *args, **kwargs: calls.append(kwargs))
    python_package = SimpleNamespace(purelib="purelib", platlib="missing")
    package = SimpleNamespace(
        module=module,
        spec={"python": SimpleNamespace(package=python_package)},
        prefix=str(tmp_path),
        import_modules=[],
    )
    monkeypatch.setattr(python_build_system, "test_part", ignore_test_part)
    python_build_system.PythonExtension.test_imports(package)
    assert calls[0]["extra_env"]["PYTHONPATH"] == str(purelib)
