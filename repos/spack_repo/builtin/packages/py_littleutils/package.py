# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyLittleutils(PythonPackage):
    """Small personal collection of python utility functions, partly just for
    fun."""

    homepage = "https://github.com/alexmojaki/littleutils"
    pypi = "littleutils/littleutils-0.2.2.tar.gz"

    maintainers("meyersbs")

    license("MIT")

    version("0.2.4", sha256="c7835b01020ced42e291118b7d78fb16bc2d9a1b4f3f42f3cb3787bb4da53d19")
    version("0.2.2", sha256="e6cae3a4203e530d51c9667ed310ffe3b1948f2876e3d69605b3de4b7d96916f")

    depends_on("python@3.8:", when="@0.2.4:", type=("build", "run"))
    depends_on("py-setuptools", type="build")
    depends_on("py-setuptools-scm+toml", when="@0.2.4:", type="build")
