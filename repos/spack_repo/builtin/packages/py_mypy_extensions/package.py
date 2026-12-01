# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyMypyExtensions(PythonPackage):
    """Experimental type system extensions for programs checked with the
    mypy typechecker."""

    homepage = "https://github.com/python/mypy_extensions"
    pypi = "mypy-extensions/mypy_extensions-0.4.3.tar.gz"

    maintainers("robertexternbrink")

    license("MIT")

    version("1.2.0", sha256="c6e275a07f1c2fc096b62940452d0eaa3f3af7de45d704787866240a7c6d5a51")
    version("1.1.0", sha256="52e68efc3284861e772bbcd66823fde5ae21fd2fdb51c62a211403730b916558")
    version("1.0.0", sha256="75dbf8955dc00442a438fc4d0666508a9a97b6bd41aa2f0ffe9d2f2725af0782")
    version("0.4.3", sha256="2d82818f5bb3e369420cb3c4060a7970edba416647068eb4c5343488a6c604a8")

    depends_on("python@3.10:", type=("build", "run"), when="@1.2:")
    depends_on("python@3.8:", type=("build", "run"), when="@1.1:1.1")
    depends_on("py-flit-core@3.11:4", type="build", when="@1.2:")
    depends_on("py-flit-core@3.11:3", type="build", when="@1.1:1.1")
    depends_on("py-setuptools", type="build", when="@:1.0")
