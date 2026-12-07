# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

"""Helpers for the external detection of the components of NVIDIA HPC-X.

An HPC-X installation is a directory with ``hpcx-init.sh`` that has the components in
subdirectories (``ompi5``, ``ucx``, ``ucx/mt``, ``ucc``, ``hcoll``, ``sharp``, ...). The recipes
of these components detect them inside such a tree and refer to the other components of the
same tree in the detected spec (see ``hpcx-mpi``).

``utils/hpcx_rebuild.sh`` of HPC-X rebuilds Open MPI (e.g. with another compiler) into another
subdirectory of the installation, ``<root>/<name>``, optionally also UCX (``<root>/ucx/<name>``),
and writes the init script ``<root>/<name>.sh`` for it."""

import fnmatch
import os
import pathlib
import re
from typing import List, Optional

from spack.package import Spec, join_path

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


def hpcx_init_script(root: str, mpi_prefix: Optional[str] = None) -> Optional[str]:
    """The init script of the HPC-X installation in ``root`` for its Open MPI in ``mpi_prefix``:
    ``<root>/<name>.sh`` for an Open MPI in ``<root>/<name>`` if there is one (written by
    ``utils/hpcx_rebuild.sh``), else ``hpcx-mt-init.sh`` (the multi-threaded UCX), else
    ``hpcx-init.sh``."""
    candidates = ["hpcx-mt-init.sh", HPCX_INIT_SCRIPT]
    if mpi_prefix:
        candidates.insert(0, f"{os.path.basename(os.path.normpath(mpi_prefix))}.sh")
    for name in candidates:
        path = join_path(root, name)
        if os.path.isfile(path):
            return path
    return None


def hpcx_component_dir(
    root: str, variable: str, mpi_prefix: Optional[str] = None
) -> Optional[str]:
    """The directory of a component of the HPC-X installation in ``root`` as the init script for
    the Open MPI in ``mpi_prefix`` sets it (``variable`` is e.g. ``HPCX_UCX_DIR``), or None."""
    script = hpcx_init_script(root, mpi_prefix)
    if script is None:
        return None
    pattern = re.compile(r"^\s*export\s+%s=\$\{HPCX_DIR\}/(\S+?)/?\s*$" % re.escape(variable))
    try:
        with open(script) as f:
            for line in f:
                match = pattern.match(line)
                if match:
                    path = join_path(root, match.group(1))
                    return path if os.path.isdir(path) else None
    except OSError:
        pass
    return None


def hpcx_dependencies(root: str, *packages, mpi_prefix: Optional[str] = None) -> List[Spec]:
    """The given components of the HPC-X installation in ``root``, as dependencies of another
    component in its detected spec. ``packages`` are package classes with an
    ``hpcx_spec(root, mpi_prefix)`` class method that returns the spec of the component with its
    prefix (``external_path``), as used with the Open MPI in ``mpi_prefix`` (the default Open MPI
    if None); components that are not found are skipped.

    ``spack external find`` writes a dependency on a spec with a prefix as a reference to the
    ``id`` of the external at that prefix, which has to be detected in the same run or be in
    packages.yaml already. Older versions of Spack write ``^name@version`` into the spec string
    instead, which Spack resolves against the other externals when it reads packages.yaml."""
    specs = (package.hpcx_spec(root, mpi_prefix) for package in packages)
    return [spec for spec in specs if spec]


def add_dependencies(spec: Spec, dependencies: List[Spec]) -> Spec:
    """Adds the ``dependencies`` (see ``hpcx_dependencies``) to a detected ``spec``."""
    for dependency in dependencies:
        spec.add_dependency_edge(dependency, depflag=0, virtuals=())
    return spec


def detect_hpcx_dependencies(*layouts: str):
    """Class decorator for a component of HPC-X that is detected by ``determine_version`` and
    ``determine_variants``: the specs it detects in an HPC-X installation (``<root>/<layout>``,
    see ``hpcx_root``) get the dependencies that its class method ``hpcx_dependencies(root,
    prefix, spec)`` returns (``prefix`` is the one of the component). Other installations are
    detected as before."""

    def decorator(cls):
        detect = cls.determine_spec_details

        def determine_spec_details(cls, prefix, objs_in_prefix):
            specs = detect(prefix, objs_in_prefix)
            root = hpcx_root(prefix, *layouts)
            if root is not None:
                for spec in specs or []:
                    component = os.path.dirname(prefix)
                    add_dependencies(spec, cls.hpcx_dependencies(root, component, spec))
            return specs

        cls.determine_spec_details = classmethod(determine_spec_details)
        return cls

    return decorator
