# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

"""Helpers for the external detection of the components of NVIDIA HPC-X.

An HPC-X installation is a directory with ``hpcx-init.sh`` that has the components in
subdirectories (``ompi5``, ``ucx``, ``ucx/mt``, ``ucc``, ``hcoll``, ``sharp``, ...). The recipes
of these components detect them inside such a tree and refer to the other components of the
same tree in the detected spec (see ``hpcx-mpi``)."""

import fnmatch
import os
import pathlib
from typing import List, Optional

from spack.package import join_path

#: File in the root directory of every HPC-X installation
HPCX_INIT_SCRIPT = "hpcx-init.sh"


def is_hpcx_root(root: str) -> bool:
    """Whether ``root`` is the root directory of an NVIDIA HPC-X installation."""
    return os.path.exists(join_path(root, HPCX_INIT_SCRIPT))


def hpcx_root(directory: str, *layouts: str) -> Optional[str]:
    """The root of the NVIDIA HPC-X installation if ``directory`` is ``<root>/<layout>`` for one
    of the ``layouts`` (e.g. ``"ucc/bin"``; ``*`` matches one path component), else None."""
    parts = pathlib.PurePath(directory).parts
    for layout in layouts:
        pattern = pathlib.PurePath(layout).parts
        n = len(pattern)
        if len(parts) > n and all(
            fnmatch.fnmatchcase(part, glob) for part, glob in zip(parts[-n:], pattern)
        ):
            root = str(pathlib.PurePath(*parts[:-n]))
            if is_hpcx_root(root):
                return root
    return None


def hpcx_references(root: str, *packages) -> List[str]:
    """References (``^name@version``) to the given components of the HPC-X installation in
    ``root``, for the detected spec of another component. ``packages`` are package classes with
    an ``hpcx_spec(root)`` class method; components that are not found are skipped.

    Spack resolves the references against the other externals when it reads packages.yaml, so
    the components have to be detected in the same ``spack external find`` run."""
    specs = (package.hpcx_spec(root) for package in packages)
    return [f"^{spec}" for spec in specs if spec]
