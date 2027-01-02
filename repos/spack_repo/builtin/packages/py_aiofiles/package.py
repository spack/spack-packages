# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyAiofiles(PythonPackage):
    """aiofiles is an Apache2 licensed library, written in Python, for
    handling local disk files in asyncio applications."""

    homepage = "https://github.com/Tinche/aiofiles"
    pypi = "aiofiles/aiofiles-0.5.0.tar.gz"

    license("Apache-2.0")

    version("25.1.0", sha256="a8d728f0a29de45dc521f18f07297428d56992a742f0cd2701ba86e44d23d5b2")
    version("0.7.0", sha256="a1c4fc9b2ff81568c83e21392a82f344ea9d23da906e4f6a52662764545e19d4")
    version("0.5.0", sha256="98e6bcfd1b50f97db4980e182ddd509b7cc35909e903a8fe50d8849e02d815af")

    depends_on("python@3.9:", when="@25.1:", type=("build", "run"))
    depends_on("python@3.6:3", when="@0.7:", type=("build", "run"))
    depends_on("py-hatchling", when="@23.2:", type="build")
    depends_on("py-hatch-vcs", when="@25.1:", type="build")

    # Historical dependencies
    depends_on("py-poetry-core@1:", when="@0.7:23.1", type="build")
    depends_on("py-setuptools", when="@:0.6", type="build")
