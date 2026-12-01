# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyLoky(PythonPackage):
    """Reusable Process Pool Executor"""

    homepage = "https://loky.readthedocs.io"
    pypi = "loky/loky-3.5.1.tar.gz"

    maintainers("robertexternbrink")

    license("BSD-3-Clause", checked_by="RobertMaaskant")

    version("3.7.0", sha256="80928106fe18b5300c6f1b3a871d71e68a81dc9b2fe5c8ee4afe93bb9ba6424d")
    version("3.5.1", sha256="bcd1d718f005d06b099da856305cb337be36f552d49794f0b86df628a885eefe")

    depends_on("py-setuptools", type="build")
    depends_on("py-setuptools@61.2:", when="@3.5.2:", type="build")
    depends_on("python@3.9:", type=("build", "run"))
    depends_on("python@3.10:", when="@3.6:", type=("build", "run"))
    depends_on("py-cloudpickle", type=("build", "run"))
