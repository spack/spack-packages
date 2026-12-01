# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

import os

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyNdindex(PythonPackage):
    """A Python library for manipulating indices of ndarrays."""

    homepage = "https://quansight-labs.github.io/ndindex/"
    pypi = "ndindex/ndindex-1.7.tar.gz"

    maintainers("robertexternbrink")

    license("MIT")

    version("1.10.1", sha256="0f6113c1f031248f8818cbee1aa92aa3c9472b7701debcce9fddebcd2f610f11")
    version("1.7", sha256="bf9bd0b76eeada1c8275e04091f8291869ed2b373b7af48e56faf7579fd2efd2")

    depends_on("python@3.9:", when="@1.9:", type=("build", "run"))
    depends_on("c", when="@1.9:", type="build")
    depends_on("cxx", when="@1.10:", type="build")
    depends_on("py-setuptools", type="build")
    depends_on("py-cython", when="@1.9:", type="build")
    depends_on("py-packaging", when="@1.10:", type="build")
    depends_on("py-versioneer@0.29: +toml", when="@:1.9", type="build")

    @run_before("install", when="@:1.9")
    def no_versioner(self):
        os.remove("versioneer.py")
