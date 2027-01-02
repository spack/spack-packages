# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Lob(CMakePackage):
    """An exterior ballistics calculation library in C++14 with a C99 ABI."""

    homepage = "https://github.com/joelbenway/lob"
    url = "https://github.com/joelbenway/lob/archive/refs/tags/v0.16.6.tar.gz"
    git = "https://github.com/joelbenway/lob.git"

    maintainers("joelbenway")

    license("GPL-3.0-or-later", checked_by="joelbenway")

    version("0.16.6", sha256="cb093d20f02d8aacde030fc595e081097ce18c978d76f3ff1ff21cd46c7a6f7e")

    variant("shared", default=True, description="Build shared libraries")

    depends_on("cxx", type="build")
    depends_on("cmake@3.14:", type="build")

    def cmake_args(self):
        return [
            self.define_from_variant("BUILD_SHARED_LIBS", "shared"),
            self.define("LOB_DEVELOPER_MODE", False),
            self.define("LOB_PYTHON", False),
            self.define("BUILD_EXAMPLES", False),
            self.define("BUILD_BENCHMARKS", False),
            self.define("BUILD_TOOLS", False),
            self.define("CMAKE_INSTALL_INCLUDEDIR", "include"),
        ]
