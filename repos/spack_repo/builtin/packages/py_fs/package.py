# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyFs(PythonPackage):
    """Python's filesystem abstraction layer"""

    homepage = "https://github.com/PyFilesystem/pyfilesystem2"
    pypi = "fs/fs-2.4.14.tar.gz"

    maintainers("robertexternbrink")

    license("MIT")

    version("2.4.16", sha256="ae97c7d51213f4b70b6a958292530289090de3a7e15841e108fbe144f069d313")
    version("2.4.14", sha256="9555dc2bc58c58cac03478ac7e9f622d29fe2d20a4384c24c90ab50de2c7b36c")
    version("0.5.4", sha256="ba2cca8773435a7c86059d57cb4b8ea30fda40f8610941f7822d1ce3ffd36197")

    depends_on("py-setuptools@38.3.0:", type="build")
    depends_on("py-setuptools@:57", type="build", when="@:0")
    depends_on("py-appdirs@1.4.3:1.4", type=("build", "run"))
    depends_on("py-setuptools@:81", when="@2.4.14:", type=("build", "run"))
    depends_on("py-pytz", when="@:2.4.15", type=("build", "run"))
    depends_on("py-six@1.10:1", type=("build", "run"))
