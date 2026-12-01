# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyNamex(PythonPackage):
    """A simple utility to separate the implementation of your Python package
    and its public API surface."""

    pypi = "namex/namex-0.0.7.tar.gz"

    maintainers("robertexternbrink")

    license("Apache-2.0")

    version("0.1.0", sha256="117f03ccd302cc48e3f5c58a296838f6b89c83455ab8683a1e85f2a430aa4306")
    version("0.0.8", sha256="32a50f6c565c0bb10aa76298c959507abdc0e850efe085dc38f3440fcb3aa90b")
    version("0.0.7", sha256="84ba65bc4d22bd909e3d26bf2ffb4b9529b608cb3f9a4336f776b04204ced69b")

    depends_on("py-setuptools", type="build")
