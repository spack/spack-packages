# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyQrcode(PythonPackage):
    """Generate QR codes"""

    homepage = "https://github.com/lincolnloop/python-qrcode"
    pypi = "qrcode/qrcode-7.3.1.tar.gz"

    maintainers("robertexternbrink")

    license("BSD-3-Clause")

    version("8.2", sha256="35c3f2a4172b33136ab9f6b3ef1c00260dd2f66f858f24d88418a015f446506c")
    version("7.3.1", sha256="375a6ff240ca9bd41adc070428b5dfc1dcfbb0f2507f1ac848f6cded38956578")

    depends_on("python@3.6:", type=("build", "run"))
    depends_on("python@3.9:3", when="@8:", type=("build", "run"))

    depends_on("py-setuptools", when="@:7", type="build")
    depends_on("py-poetry-core", when="@8:", type="build")

    depends_on("py-pillow", type=("build", "run"))
    depends_on("py-pillow@9.1.0:", when="@7.4:", type=("build", "run"))
    depends_on("py-colorama", when="@7.4: platform=windows", type=("build", "run"))
    depends_on("py-typing-extensions", when="@:7", type=("build", "run"))
