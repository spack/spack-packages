# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyHiredis(PythonPackage):
    """Python extension that wraps protocol parsing code in hiredis.
    It primarily speeds up parsing of multi bulk replies."""

    homepage = "https://github.com/redis/hiredis-py"
    pypi = "hiredis/hiredis-1.1.0.tar.gz"

    maintainers("robertexternbrink")

    license("BSD-3-Clause")

    version("3.5.0", sha256="c227592cc56b7df247abe4755c26723965be68972be2149fa441ac33d82131ba")
    version("1.1.0", sha256="996021ef33e0f50b97ff2d6b5f422a0fe5577de21a8873b58a779a5ddd1c3132")

    depends_on("c", type="build")  # generated

    depends_on("python@3.9:", when="@3.5:", type=("build", "run"))
    depends_on("python@2.7:2.8,3.4:", type=("build", "run"))
    depends_on("py-setuptools", type="build")
