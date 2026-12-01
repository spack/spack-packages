# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyTestscenarios(PythonPackage):
    """Testscenarios, a pyunit extension for dependency injection"""

    homepage = "https://launchpad.net/testscenarios"
    pypi = "testscenarios/testscenarios-0.5.0.tar.gz"

    maintainers("robertexternbrink")

    license("Apache-2.0 OR BSD-3-Clause")

    version("0.7.0", sha256="da185ee316d877021beb6395f2d80ced22a99c2876c42d54994e3bad3c3daf4d")
    version("0.5.0", sha256="c257cb6b90ea7e6f8fef3158121d430543412c9a87df30b5dde6ec8b9b57a2b6")

    depends_on("python@3.10:", when="@0.6:", type=("build", "run"))
    depends_on("py-hatchling", when="@0.6:", type="build")
    depends_on("py-hatch-vcs", when="@0.6:", type="build")
    depends_on("py-setuptools", when="@:0.5", type="build")
