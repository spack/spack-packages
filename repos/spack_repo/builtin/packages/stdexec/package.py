# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Stdexec(CMakePackage):
    """The proposed C++ framework for asynchronous and parallel programming."""

    homepage = "https://github.com/NVIDIA/stdexec"
    url = "https://github.com/NVIDIA/stdexec/archive/v0.11.0.tar.gz"
    git = "https://github.com/NVIDIA/stdexec.git"
    maintainers("msimberg", "aurianer")

    license("Apache-2.0")

    version("main", branch="main")
    version(
        "0.11.0",
        sha256="6dbc47da4cbc0ca50bbcf6812eb63a195de298f5091ffbc55d30074d81ee91a4",
        preferred=True,
    )
    version("25.09", sha256="46651430312b1f66a9120dde3daa578e9c9eba709e135d5e508ad5f8f4f18dab")
    version("25.03.rc1", sha256="dc45560a7f68b9d7734e81e0a080fc13937b0f06b745631e9552af623bfb1f74")
    version("24.09", sha256="d2d811c852dc6c53527a244a54ae343d6b65a50c23ea49f93723e3082435fff4")
    version("23.03", sha256="2c9dfb6e56a190543049d2300ccccd1b626f4bb82af5b607869c626886fadd15")

    depends_on("cxx", type="build")

    depends_on("cmake@3.23.1:", type="build", when="@23:")
    depends_on("cmake@3.25:", type="build", when="@24:")
    depends_on("cmake@3.28:", type="build", when="@0.11:22")
    depends_on("rapids-cmake", type="build")

    conflicts("%gcc@:10")
    conflicts("%clang@:12")

    def url_for_version(self, version):
        if version > Version("23"):
            return f"https://github.com/NVIDIA/stdexec/archive/nvhpc-{version}.tar.gz"
        return f"https://github.com/NVIDIA/stdexec/archive/v{version}.tar.gz"

    @when("@:23.03")
    def build(self, spec, prefix):
        pass

    def cmake_args(self):
        return [
            self.define(
                "FETCHCONTENT_SOURCE_DIR_RAPIDS-CMAKE",
                join_path(self.spec["rapids-cmake"].prefix.lib.cmake, "rapids-cmake"),
            ),
            self.define("STDEXEC_BUILD_TESTS", self.run_tests),
            self.define("STDEXEC_BUILD_EXAMPLES", False),
        ]
