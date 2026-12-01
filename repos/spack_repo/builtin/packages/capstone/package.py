# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Capstone(CMakePackage):
    """Capstone is a lightweight multi-platform,
    multi-architecture disassembly framework."""

    homepage = "https://www.capstone-engine.org/"
    url = "https://github.com/capstone-engine/capstone/archive/4.0.1.tar.gz"
    git = "https://github.com/capstone-engine/capstone.git"

    maintainers("robertexternbrink")

    license("BSD-3-Clause-Clear")

    version("next", branch="next")
    version(
        "5.0.9",
        sha256="1b70351879f6998998ebcbe09bd5f3c5e27127e985af14722cbe52c11c35178e",
        url="https://github.com/capstone-engine/capstone/releases/download/5.0.9/capstone-5.0.9.tar.xz",
    )
    version(
        "5.0.1",
        sha256="2b9c66915923fdc42e0e32e2a9d7d83d3534a45bb235e163a70047951890c01a",
        deprecated=True,
    )
    version("4.0.2", sha256="7c81d798022f81e7507f1a60d6817f63aa76e489aa4e7055255f21a22f5e526a")
    version("4.0.1", sha256="79bbea8dbe466bd7d051e037db5961fdb34f67c9fac5c3471dd105cfb1e05dc7")

    depends_on("cmake@3.15:", type="build", when="@5")
    depends_on("c", type="build")
    depends_on("cxx", type="build")

    def cmake_args(self):
        args = ["-DCMAKE_POSITION_INDEPENDENT_CODE:BOOL=TRUE"]

        # Always build the shared libraries
        if self.spec.satisfies("@next"):
            args.append("-DCAPSTONE_BUILD_SHARED_LIBS:BOOL=TRUE")
        else:
            args.append("-DBUILD_SHARED_LIBS:BOOL=TRUE")

        return args
