# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Boys(CMakePackage):
    """The Boys function for quantum chemistry, as C++20 headers for CPUs and
    CUDA devices with proved error bounds."""

    homepage = "https://github.com/myamlak/boys"
    url = "https://github.com/myamlak/boys/archive/refs/tags/v6.1.1.tar.gz"
    git = "https://github.com/myamlak/boys.git"

    maintainers("myamlak")

    license("BSD-3-Clause")

    version("6.1.1", sha256="6e4fdc946c5016909692bdb9d5514b73e41af2b43f3e2188a9c1de707642f1f9")

    variant(
        "compiled",
        default=False,
        description="Build the compiled library with the interface for C, Fortran and Python",
    )
    variant("shared", default=True, when="+compiled", description="Build it as a shared library")

    depends_on("cxx", type="build")
    depends_on("cmake@3.25:", type="build")

    conflicts("%gcc@:11", msg="boys needs C++20: GCC 12 or later")
    conflicts("%clang@:15", msg="boys needs C++20: Clang 16 or later")

    def cmake_args(self):
        args = [
            self.define("BOYS_BUILD_TESTS", False),
            self.define("BOYS_BUILD_EXAMPLES", False),
            self.define("BOYS_BUILD_PROBE", False),
            self.define_from_variant("BOYS_BUILD_COMPILED", "compiled"),
        ]
        if self.spec.satisfies("+compiled"):
            args.append(self.define_from_variant("BUILD_SHARED_LIBS", "shared"))
        return args
