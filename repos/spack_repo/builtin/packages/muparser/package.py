# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Muparser(CMakePackage):
    """C++ math expression parser library."""

    homepage = "https://beltoforion.de/en/muparser/"
    git = "https://github.com/beltoforion/muparser.git"
    url = "https://github.com/beltoforion/muparser/archive/refs/tags/v2.4.0.tar.gz"

    maintainers("jcortial-safran")

    license("BSD-2-Clause", checked_by="jcortial-safran")

    version("2.4.0", sha256="efe2cbb20e7beb9ecb6c236ebe99277d2afed751fbb49d8785856a8e02bb3e25")
    version("2.3.5", sha256="20b43cc68c655665db83711906f01b20c51909368973116dfc8d7b3c4ddb5dd4")
    version("2.3.4", sha256="0c3fa54a3ebf36dda0ed3e7cd5451c964afbb15102bdbcba08aafb359a290121")
    version("2.2.6.1", sha256="d2562853d972b6ddb07af47ce8a1cdeeb8bb3fa9e8da308746de391db67897b3")

    variant("samples", default=True, description="enable samples", when="build_system=cmake")
    variant(
        "openmp", default=False, description="enable OpenMP support", when="build_system=cmake"
    )
    variant(
        "wide_char",
        default=False,
        description="enable wide character strings in place of ASCII",
        when="build_system=cmake",
    )
    variant("shared", default=True, description="enable shared libs", when="build_system=cmake")

    depends_on("c", type="build")
    depends_on("cxx", type="build")

    def cmake_args(self):
        return [
            self.define_from_variant("ENABLE_SAMPLES", "samples"),
            self.define_from_variant("ENABLE_OPENMP", "openmp"),
            self.define_from_variant("BUILD_SHARED_LIBS", "shared"),
            self.define_from_variant("ENABLE_WIDE_CHAR", "wide_char"),
        ]
