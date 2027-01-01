# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyCxxheaderparser(PythonPackage):
    """Modern C++ header parser"""

    homepage = "https://github.com/robotpy/cxxheaderparser"
    pypi = "cxxheaderparser/cxxheaderparser-2.2.0.tar.gz"

    license("BSD-3-Clause")

    version("2.2.0", sha256="220f9f4efadfbc8ebbbdea82ae0ba0e11d82f118efce3b701f19945a937cb515")

    depends_on("python@3.6:", type=("build", "run"))
    depends_on("py-hatchling", type="build")
    depends_on("py-hatch-vcs", type="build")
