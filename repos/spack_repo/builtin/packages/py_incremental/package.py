# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyIncremental(PythonPackage):
    """A small library that versions your Python projects."""

    homepage = "https://github.com/twisted/incremental"
    pypi = "incremental/incremental-21.3.0.tar.gz"

    maintainers("robertexternbrink")

    license("MIT")

    version("24.11.0", sha256="87d3480dbb083c1d736222511a8cf380012a8176c2456d01ef483242abbbcf8c")
    version("24.7.2", sha256="fb4f1d47ee60efe87d4f6f0ebb5f70b9760db2b2574c59c8e8912be4ebd464c9")
    version("21.3.0", sha256="02f5de5aff48f6b9f665d99d48bfc7ec03b6e3943210de7cfc88856d755d6f57")

    depends_on("py-hatchling@1.6.0:", type="build", when="@24.11:")
    depends_on("py-setuptools", type="build", when="@:24.7")
    depends_on("py-setuptools@61.0:", type="build", when="@24.7")

    depends_on("python@3.8:", type=("build", "run"), when="@24.7:")
    depends_on("py-packaging@17.0:", type=("build", "run"), when="@24.11:")
    depends_on("py-tomli", type="run", when="@24.11: ^python@:3.10")
    depends_on("py-tomli", type=("build", "run"), when="@24.7 ^python@:3.10")
