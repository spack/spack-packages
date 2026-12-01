# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyTempita(PythonPackage):
    """A very small text templating language"""

    homepage = "https://pypi.org/project/Tempita"
    pypi = "tempita/Tempita-0.5.2.tar.gz"

    maintainers("robertexternbrink")

    license("MIT")

    version(
        "0.6.0",
        sha256="76e15de0137e5011c22949cc15a5161f623fe6a31655751c6d765db6bbac27b6",
        url="https://files.pythonhosted.org/packages/source/t/tempita/tempita-0.6.0.tar.gz",
    )
    version("0.5.2", sha256="cacecf0baa674d356641f1d406b8bff1d756d739c46b869a54de515d08e6fc9c")

    depends_on("python@3:", when="@0.6:", type=("build", "run"))
    depends_on("py-setuptools", type="build")
    depends_on("py-setuptools@:57", when="@:0.5", type="build")
