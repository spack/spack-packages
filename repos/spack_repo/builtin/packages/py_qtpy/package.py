# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyQtpy(PythonPackage):
    """QtPy: Abtraction layer for PyQt5/PyQt4/PySide/PySide2"""

    homepage = "https://github.com/spyder-ide/qtpy"
    pypi = "QtPy/QtPy-1.2.1.tar.gz"

    maintainers("robertexternbrink")

    license("MIT")

    version(
        "2.4.3",
        sha256="db744f7832e6d3da90568ba6ccbca3ee2b3b4a890c3d6fbbc63142f6e4cdf5bb",
        url="https://files.pythonhosted.org/packages/source/q/qtpy/qtpy-2.4.3.tar.gz",
    )
    version("2.4.1", sha256="a5a15ffd519550a1361bdc56ffc07fda56a6af7292f17c7b395d4083af632987")
    version("1.11.2", sha256="d6e4ae3a41f1fcb19762b58f35ad6dd443b4bdc867a4cb81ef10ccd85403c92b")
    version("1.7.1", sha256="e97275750934b3a1f4d8e263f5b889ae817ed36f26867ab0ce52be731ab1ed9e")
    version("1.2.1", sha256="5803ce31f50b24295e8e600b76cc91d7f2a3140a5a0d526d40226f9ec5e9097d")

    apis = ["pyqt5", "pyqt4", "pyside2", "pyside6"]

    variant("api", default="pyqt5", description="Default QT API", values=apis, multi=False)

    depends_on("python@3.7:", when="@2.4.1:", type=("build", "run"))
    depends_on("python@2.7:2.8,3.6:", when="@1.10.0:", type=("build", "run"))
    depends_on("py-setuptools@42:", when="@2.4.1:", type="build")
    depends_on("py-setuptools", type="build")
    depends_on("py-packaging", when="@2.4.1:", type=("build", "run"))
    for api in apis:
        depends_on("py-" + api, when="api=" + api, type="run")

    def setup_run_environment(self, env: EnvironmentModifications) -> None:
        env.set("QT_API", self.spec.variants["api"].value)
