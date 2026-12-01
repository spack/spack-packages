# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyAiosqlite(PythonPackage):
    """asyncio bridge to the standard sqlite3 module"""

    homepage = "https://aiosqlite.omnilib.dev"
    pypi = "aiosqlite/aiosqlite-0.17.0.tar.gz"

    maintainers("robertexternbrink")

    license("MIT")

    version("0.22.1", sha256="043e0bd78d32888c0a9ca90fc788b38796843360c855a7262a532813133a0650")
    version("0.17.0", sha256="f0e6acc24bc4864149267ac82fb46dfb3be4455f99fe21df82609cc6e6baee51")

    depends_on("python@3.7:", when="@0.18:", type=("build", "run"))
    depends_on("python@3.8:", when="@0.20:", type=("build", "run"))
    depends_on("python@3.9:", when="@0.21:", type=("build", "run"))
    depends_on("python@3.6:", type=("build", "run"))
    depends_on("py-typing-extensions@3.7.2:", when="@:0.17", type=("build", "run"))
    depends_on("py-typing-extensions@4:", when="@0.18:0.19 ^python@:3.7", type=("build", "run"))
    depends_on("py-typing-extensions@4:", when="@0.20:0.21", type=("build", "run"))
    depends_on("py-flit-core@2:3", type="build")
    depends_on("py-flit-core@3.8:3", when="@0.21:", type="build")

    # aiosqlite.test requires aiounittests, not yet in spack
    import_modules = ["aiosqlite"]
