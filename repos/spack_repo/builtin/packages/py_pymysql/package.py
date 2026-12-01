# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPymysql(PythonPackage):
    """Pure-Python MySQL client library"""

    homepage = "https://github.com/PyMySQL/PyMySQL/"
    pypi = "pymysql/PyMySQL-0.9.2.tar.gz"

    maintainers("robertexternbrink")

    license("MIT")

    version(
        "1.2.4",
        sha256="491558165b8e11f3644c5f9cfb30cc9c9111ffd54e53d3aa91b9a0a20be2294f",
        url="https://files.pythonhosted.org/packages/source/p/pymysql/pymysql-1.2.4.tar.gz",
    )
    version(
        "0.9.2",
        sha256="9ec760cbb251c158c19d6c88c17ca00a8632bac713890e465b2be01fdc30713f",
        deprecated=True,
    )

    variant("rsa", default=True, when="@1.2:", description="Enable RSA password authentication")

    depends_on("py-setuptools", type="build")
    depends_on("py-setuptools@77:", when="@1.2:", type="build")
    depends_on("python@3.9:", when="@1.2:", type=("build", "run"))
    depends_on("py-cryptography", when="@:1.1", type=("build", "run"))
    depends_on("py-cryptography@46.0.7:", when="@1.2: +rsa", type=("build", "run"))
