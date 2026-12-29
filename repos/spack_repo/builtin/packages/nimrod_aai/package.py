# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class NimrodAai(CMakePackage):
    """NIMROD infrastructure for FEM evaluation, integration and linear algebra
    solves with device accelerated computing through OpenACC and abstract types
    enabled by modern Fortran.
    """

    homepage = "https://gitlab.com/NIMRODteam/open/nimrod-aai"
    url = "https://gitlab.com/NIMRODteam/open/nimrod-aai/-/archive/26.10/nimrod-aai-26.10.tar.gz"
    git = "https://gitlab.com/NIMRODteam/open/nimrod-aai.git"

    maintainers("jacobrking")
    license("BSD-2-Clause")

    version("main", branch="main")
    version("26.10", sha256="9cf951139a08b715becb64aea204d40a89266e703051e08d47a66c27895a9699")
    version("26.4", sha256="d43e7d15ce909bf16090838e10269295b4a09f45420d9d101804f024ef860ca2")
    version("25.7", sha256="6b4cc6b2a81be33cfa82d76518ffa48575a9a4651da2b292449c3ac0d42894af")
    version("24.2", sha256="3fdf6f54a3f0a2cb91e6217661edca6e1d96653d6947d918d330b96fca618342")
    version("23.9", sha256="01029e578a89d85a62d925040667dfd8323db7d6aa0b1d728eeff9331af4994b")
    version("23.6", sha256="8ee5c53f4084034c03756cd403cf18281ec81945f0a792f94417c263d38b6add")

    variant("cudss", default=False, description="Whether to link with the cuDSS Direct Solver")
    variant("debug", default=False, description="Whether to enable debug code")
    variant("enable_shared", default=True, description="Whether to build and use shared libraries")
    variant(
        "ginkgo",
        default=False,
        description="Whether to link with the Ginkgo Linear Algebra Library",
    )
    variant("lapack", default=True, description="Whether to link with LAPACK")
    variant("mpi", default=False, description="Whether to enable MPI")
    variant("nvtx_profile", default=False, description="Whether to enable NVTX profiling")
    variant("openacc", default=False, description="Whether to enable OpenACC")
    variant(
        "openacc_autocompare", default=False, description="Whether to enable OpenACC autocompare"
    )
    variant("openacc_cc", default="native", description="OpenACC compute capability")
    variant(
        "superlu", default=True, description="Whether to link SuperLU (DIST with +mpi) library"
    )
    variant("time_level1", default=False, description="Whether to add timings at level 1")
    variant("time_level2", default=False, description="Whether to add timings at level 2")
    variant(
        "trap_fp_exceptions",
        default=False,
        description="Whether to enable trapping of floating point exceptions",
    )

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("fortran", type="build")

    depends_on("cmake", type="build")
    depends_on("hdf5+fortran")
    depends_on("cudss", when="+cudss")
    # cuDSS support (ENABLE_CUDSS) was added in 26.4
    conflicts("+cudss", when="@:25.7")
    # Releases through 26.10 and main use the pre-v1.0 cuDSS interface
    depends_on("cudss@:0", when="@:26.10+cudss")
    depends_on("cudss@:0", when="@main+cudss")
    with when("+ginkgo"):
        depends_on("ginkgo~mpi")
        depends_on("ginkgo+cuda", when="+openacc")
    depends_on("lapack", when="+lapack")
    depends_on("mpi", when="+mpi")
    with when("+superlu"):
        depends_on("superlu@7:", when="~mpi")
        with when("+mpi"):
            depends_on("superlu-dist+parmetis")
            depends_on("superlu-dist+cuda", when="+openacc")
    with when("+mpi"):
        conflicts("+superlu", when="~lapack")

    def cmake_args(self):
        args = [
            self.define_from_variant("ENABLE_CUDSS", "cudss"),
            self.define_from_variant("DEBUG", "debug"),
            self.define_from_variant("ENABLE_GINKGO", "ginkgo"),
            self.define_from_variant("ENABLE_LAPACK", "lapack"),
            self.define_from_variant("ENABLE_MPI", "mpi"),
            self.define_from_variant("ENABLE_OPENACC", "openacc"),
            self.define_from_variant("ENABLE_SHARED", "enable_shared"),
            self.define_from_variant("ENABLE_SUPERLU", "superlu"),
            self.define_from_variant("NVTX_PROFILE", "nvtx_profile"),
            self.define_from_variant("TIME_LEVEL1", "time_level1"),
            self.define_from_variant("TIME_LEVEL2", "time_level2"),
            self.define_from_variant("TRAP_FP_EXCEPTIONS", "trap_fp_exceptions"),
        ]
        if "+openacc" in self.spec:
            args += [
                self.define_from_variant("ENABLE_OPENACC_AUTOCOMPARE", "openacc_autocompare"),
                self.define_from_variant("OPENACC_CC", "openacc_cc"),
            ]
        return args

    @run_after("build")
    @on_package_attributes(run_tests=True)
    def check(self):
        with working_dir(self.build_directory):
            ctest("--output-on-failure")
