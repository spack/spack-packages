# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyTensorproof(PythonPackage):
    """Numerical and symbolic auditing tools for energy conditions in GR spacetimes."""

    homepage = "https://github.com/RakTikoo/tensorproof"
    pypi = "tensorproof/tensorproof-0.1.0.tar.gz"

    license("MIT", checked_by="RakTikoo")
    maintainers("RakTikoo")

    version("0.1.0", sha256="b5d8af2d2836052ad0e36a2c2a211d903b4dfd43e7e6b78db3f97578faa92772")

    depends_on("python@3.10:", type=("build", "run"))
    depends_on("py-setuptools@61:", type="build")
    depends_on("py-numpy@1.24:", type=("build", "run"))
    depends_on("py-mpmath@1.2:", type=("build", "run"))
