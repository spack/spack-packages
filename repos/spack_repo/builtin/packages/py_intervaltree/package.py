# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyIntervaltree(PythonPackage):
    """Editable interval tree data structure for Python 2 and 3."""

    homepage = "https://github.com/chaimleib/intervaltree"
    url = "https://github.com/chaimleib/intervaltree/archive/3.0.2.tar.gz"

    maintainers("robertexternbrink")

    license("Apache-2.0")

    version("3.2.1", sha256="577cf1353fb80ed2051b66d78b9f1df51051abd398eb1bac26838793bfc8e69e")
    version("3.0.2", sha256="e8ab75b66077f2e5fb85ac56cb6df834689edb048d38601d53d8867cce3b77d1")
    version("2.1.0", sha256="e444398cbc9582a51c372a344cc7e05d53c53daaac2aae827951ff88554b96ff")

    depends_on("py-sortedcontainers", type=("build", "run"))
    depends_on("py-sortedcontainers@2.0:2", when="@3:3.1", type=("build", "run"))
    depends_on("python@2.7.18:2.7,3.5:", when="@3.2:", type=("build", "run"))
    depends_on("py-setuptools", when="@:3.1", type="build")
    depends_on("py-hatchling", when="@3.2:", type="build")
    depends_on("py-uv-dynamic-versioning", when="@3.2.1:", type="build")

    @when("@3.2.1:")
    def setup_build_environment(self, env):
        env.set("UV_DYNAMIC_VERSIONING_BYPASS", str(self.version))
