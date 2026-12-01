# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyQtawesome(PythonPackage):
    """FontAwesome icons in PyQt and PySide applications"""

    homepage = "https://github.com/spyder-ide/qtawesome"
    pypi = "QtAwesome/QtAwesome-0.4.1.tar.gz"

    maintainers("robertexternbrink")

    license("MIT")

    version(
        "1.4.2",
        sha256="b2bf9351beb335095006892796f072ffd9755a2d7e5113dc71918dcd9ba4ef4a",
        url="https://files.pythonhosted.org/packages/source/q/qtawesome/qtawesome-1.4.2.tar.gz",
    )
    version("0.4.1", sha256="9ea91efeb83e8b73f814aeca898c29cade0c087acec58e91b4f384595aeb4cfd")
    version("0.3.3", sha256="c3c98ee4df0133ae42d202fea20253f8746266b4541c5df4269ca4131792ce0f")

    depends_on("py-setuptools", type="build")
    depends_on("py-qtpy", type=("build", "run"))
    depends_on("py-six", when="@:0.4", type=("build", "run"))
    depends_on("python@3.7:", when="@1.4.2:", type=("build", "run"))
