# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyQtpy(PythonPackage):
    """QtPy: Abtraction layer for PyQt5/PyQt4/PySide/PySide2"""

    homepage = "https://github.com/spyder-ide/qtpy"
    pypi = "QtPy/QtPy-1.2.1.tar.gz"

    license("MIT")

    version("2.4.3", sha256="db744f7832e6d3da90568ba6ccbca3ee2b3b4a890c3d6fbbc63142f6e4cdf5bb")
    version("2.4.2", sha256="9d6ec91a587cc1495eaebd23130f7619afa5cdd34a277acb87735b4ad7c65156")
    version("2.4.1", sha256="a5a15ffd519550a1361bdc56ffc07fda56a6af7292f17c7b395d4083af632987")
    version("2.4.0", sha256="db2d508167aa6106781565c8da5c6f1487debacba33519cedc35fa8997d424d4")
    version("2.3.1", sha256="a8c74982d6d172ce124d80cafd39653df78989683f760f2281ba91a6e7b9de8b")
    version("2.3.0", sha256="0603c9c83ccc035a4717a12908bf6bc6cb22509827ea2ec0e94c2da7c9ed57c5")
    version("2.2.1", sha256="7d5231133b772e40b4ee514b6673aca558331e4b88ca038b26c9e16c5c95524f")
    version("2.2.0", sha256="d85f1b121f24a41ad26c55c446e66abdb7c528839f8c4f11f156ec4541903914")
    version("2.1.0", sha256="ca8cd4217175186344299ee4c0f7e7adcf362c70852ba35b255a534077025c06")
    version("2.0.1", sha256="adfd073ffbd2de81dc7aaa0b983499ef5c59c96adcfdcc9dea60d42ca885eb8f")
    version("2.0.0", sha256="777e333df4d711b2ec9743117ab319dadfbd743a5a0eee35923855ca3d35cd9d")
    version("1.11.3", sha256="d427addd37386a8d786db81864a5536700861d95bf085cb31d1bea855d699557")
    version("1.11.2", sha256="d6e4ae3a41f1fcb19762b58f35ad6dd443b4bdc867a4cb81ef10ccd85403c92b")
    version("1.11.1", sha256="d471fcb9cf96315b564ad3b42ca830d0286d1049d6a44c578d3dc3836381bb91")
    version("1.11.0", sha256="bbd61f8d6480a01cec39ad94249dbde7d0a8fce2aca61ff5037b645c4fd13e02")
    version("1.10.0", sha256="3d20f010caa3b2c04835d6a2f66f8873b041bdaf7a76085c2a0d7890cdd65ea9")
    version("1.9.0", sha256="2db72c44b55d0fe1407be8fba35c838ad0d6d3bb81f23007886dc1fc0f459c8d")
    version("1.8.0", sha256="eb66998a9049d276c75f26fc31554666504a7c1732cc3edd42a434c1fed01c92")
    version("1.7.1", sha256="e97275750934b3a1f4d8e263f5b889ae817ed36f26867ab0ce52be731ab1ed9e")
    version("1.7.0", sha256="d4c540f1761e794ea26c8dabadabf0173d72e4d1d53c8679aeb31a9e953b4f3e")
    version("1.6.0", sha256="fd5c09655e58bf3a013d2940e71f069732ed67f056d4dcb2b0609a3ecd9b320f")
    version("1.5.2", sha256="4c690f90586c82c1210bb6fdf5e9ee4d1228809421dc6a349c5afacc27caabcd")
    version("1.5.1", sha256="c0c2a0a1425b2c166737ef219904be1b04567a1eff94c2ed146f033a2afb383b")
    version("1.5.0", sha256="5a121b42bd88df66c45e7c8d658045acdf63048666a32fb6726a826f8a232e02")
    version("1.4.2", sha256="1d1a4343540433a203280f162d43226e4c87489155fe4a9a6f1923ba11362bf9")
    version("1.4.1", sha256="ea3935b7a4aa25dd2ef0e755687937526ec135d3208898e4afab84c33ed3cc9f")
    version("1.4.0", sha256="8e78e7ce28015c1041be68b90f43048c9815e8c89d3362f8073feecdc70eafba")
    version("1.3.1", sha256="08af2525d59f9eb639946d5ed7a72b002103c5b7369c0ef0dd70ad2696845313")
    version("1.3.0", sha256="9262a9811b1868ed120f6a4212051d6770b35e4a16b505b2ae0b80522ef56db4")
    version("1.2.1", sha256="5803ce31f50b24295e8e600b76cc91d7f2a3140a5a0d526d40226f9ec5e9097d")

    apis = ["pyqt5", "pyqt4", "pyside2", "pyside6"]

    variant("api", default="pyqt5", description="Default QT API", values=apis, multi=False)

    depends_on("python@3.7:", when="@2.4.1:", type=("build", "run"))
    depends_on("python@2.7:2.8,3.6:", when="@1.10.0:", type=("build", "run"))
    depends_on("py-setuptools@42:", when="@2.4.1:", type="build")
    depends_on("py-setuptools", type="build")
    for api in apis:
        depends_on("py-" + api, when="api=" + api, type="run")

    def url_for_version(self, version):
        name = "QtPy"
        if version >= Version("2.4.2"):
            name = "qtpy"

        return (
            "https://files.pythonhosted.org/packages/source/Q/QtPy/{name}-{version}.tar.gz".format(
                name=name, version=version
            )
        )

    def setup_run_environment(self, env: EnvironmentModifications) -> None:
        env.set("QT_API", self.spec.variants["api"].value)
