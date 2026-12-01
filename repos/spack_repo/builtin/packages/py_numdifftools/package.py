# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyNumdifftools(PythonPackage):
    """Solves automatic numerical differentiation problems in one or more
    variables."""

    homepage = "https://github.com/pbrod/numdifftools"
    pypi = "numdifftools/numdifftools-0.9.41.tar.gz"

    maintainers("robertexternbrink")

    version("0.11.2", sha256="0508bbcea72f4706d8f4d518812bec11949d75bd0656047777d4e36357322344")
    version("0.9.41", sha256="4ef705cd3c06211b3a4e9fd05ad622be916dcfda40732f0128805a2c4be389b4")

    depends_on("python@3.7:", type=("build", "run"))
    depends_on("python@3.10:", when="@0.9.42:", type=("build", "run"))

    depends_on("py-setuptools@39.2:", when="@:0.9.41", type="build")
    depends_on("py-pdm-backend", when="@0.9.42:", type="build")
    depends_on("py-pdm-backend@2.4:", when="@0.11.2:", type="build")
    depends_on("py-numpy@1.9:", type=("build", "run"))
    depends_on("py-numpy@1.21.2:", when="@0.9.42:", type=("build", "run"))
    depends_on("py-numpy@2:", when="@0.10:", type=("build", "run"))
    depends_on("py-scipy@0.8:", type=("build", "run"))
    depends_on("py-scipy@1.7.3:", when="@0.9.42:", type=("build", "run"))
