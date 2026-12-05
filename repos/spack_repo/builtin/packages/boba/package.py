# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Boba(CMakePackage):
    """BoBa: a C++ library of low-rank tensor network (tensor train) algorithms,
    including block AMEn and DMRG solvers, with CPU and GPU back ends."""

    homepage = "https://github.com/llnl/BoBa"
    git = "https://github.com/llnl/BoBa.git"

    maintainers("pguthrey")

    license("Apache-2.0 WITH LLVM-exception")

    version("main", branch="main")

    variant("openmp", default=False, description="Build with OpenMP")

    depends_on("c", type="build")
    depends_on("cxx", type="build")

    depends_on("cmake@3.14:", type="build")
    depends_on("blt@0.7:", type="build")
    # BoBa tracks Eigen's master branch (Eigen 5 and later)
    depends_on("eigen@5:")

    # BoBa requires C++20
    conflicts("%gcc@:9", msg="BoBa requires C++20")
    conflicts("%clang@:9", msg="BoBa requires C++20")

    def cmake_args(self):
        spec = self.spec
        return [
            self.define("BLT_SOURCE_DIR", spec["blt"].prefix),
            self.define("BLT_CXX_STD", "c++20"),
            self.define("CMAKE_POSITION_INDEPENDENT_CODE", True),
            self.define_from_variant("ENABLE_OPENMP", "openmp"),
            # BoBa's own switches, plus BLT's global ones (which also cover BLT's built-in
            # third-party targets such as gtest)
            self.define("BOBA_ENABLE_TESTS", False),
            self.define("BOBA_ENABLE_EXAMPLES", False),
            self.define("BOBA_ENABLE_TUTORIALS", False),
            self.define("BOBA_ENABLE_BENCHMARKS", False),
            self.define("ENABLE_TESTS", False),
            self.define("ENABLE_EXAMPLES", False),
            self.define("ENABLE_TUTORIALS", False),
            self.define("ENABLE_BENCHMARKS", False),
            self.define("ENABLE_DOCS", False),
            self.define("ENABLE_MPI", False),
            self.define("ENABLE_CUDA", False),
            self.define("ENABLE_HIP", False),
            self.define("BOBA_ENABLE_EIGEN", True),
            self.define("EIGEN_DIR", spec["eigen"].prefix.share.eigen3.cmake),
            # BLT and Eigen come from Spack rather than BoBa's git submodules, so BoBa
            # does not install their license files
            self.define("BOBA_EXTERNAL_BLT", True),
            self.define("BOBA_EXTERNAL_EIGEN", True),
            # Umpire, Camp, fmt, RAJA, and Caliper are optional and not yet exposed here
            self.define("BOBA_ENABLE_UMPIRE", False),
            self.define("BOBA_ENABLE_CAMP", False),
            self.define("BOBA_ENABLE_FMT", False),
            self.define("BOBA_ENABLE_RAJA", False),
            self.define("BOBA_ENABLE_CALIPER", False),
        ]
