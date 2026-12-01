# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPythonSotools(PythonPackage):
    """python-sotools is a collection of tools to work with ELF shared objects"""

    pypi = "python-sotools/python-sotools-0.1.0.tar.gz"

    maintainers("robertexternbrink")

    license("BSD-3-Clause")

    version("0.1.3", sha256="866b392b5be9a5e54c8d8221bd89e6cef1b0ebdc65c61a44d1e4f6f63807be5b")
    version("0.1.0", sha256="39a088f2ca384294e19a96a82d883feb729f0f2e5ae21d9785be357124ec61f2")

    depends_on("python@3.7:", type=("build", "run"))
    depends_on("py-setuptools", type="build")
    depends_on("py-setuptools-scm", when="@0.1.1:", type="build")
    depends_on("py-pyelftools", type=("build", "run"))
