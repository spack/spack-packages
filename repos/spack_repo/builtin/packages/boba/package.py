# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack_repo.builtin.build_systems.cuda import CudaPackage
from spack_repo.builtin.build_systems.rocm import ROCmPackage

from spack.package import *


class Boba(CMakePackage, CudaPackage, ROCmPackage):
    """A C++20 library for matrix and tensor algebra on CPUs and GPUs.
    Provides tensor train, Tucker, hierarchical Tucker, and canonical polyadic
    decompositions, plus tensor solvers and uilities."""

    homepage = "https://github.com/LLNL/BoBa"
    git = "https://github.com/LLNL/BoBa.git"

    maintainers("pguthrey")
    license("Apache-2.0 WITH LLVM-exception")

    # Use the source fixes on main; the older 0.01 snapshots need package patches.
    version("main", branch="main", submodules=False)

    variant("cxxstd", default="20", values=("20",), multi=False, description="C++ standard")
    variant("shared", default=False, description="Build shared libraries")
    variant("openmp", default=False, description="Enable OpenMP")
    variant("hdf5", default=True, description="Enable HDF5 tensor I/O")
    variant("zlib", default=False, description="Find zlib for package dependencies")
    variant("raja", default=False, description="Enable RAJA reductions")
    variant("umpire", default=False, description="Enable Umpire memory management")
    variant("caliper", default=False, description="Enable Caliper instrumentation")
    variant("fft", default=False, description="Enable optional GPU FFT support")
    variant("tests", default=False, description="Build BoBa tests")

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("cmake@3.18:", type="build")
    depends_on("cmake@3.25:", when="+cuda", type="build")
    depends_on("cmake@3.21:", when="+rocm", type="build")
    depends_on("blt@0.7:", type="build")
    depends_on("pkgconfig", type="build")
    depends_on("eigen@5:")
    depends_on("fmt+pic")

    # BoBa links the hdf5-static CMake target.
    depends_on("hdf5~shared~mpi build_system=cmake", when="+hdf5")
    depends_on("zlib-api", when="+zlib")
    depends_on("raja@2024: cxxstd=20", when="+raja")
    depends_on("umpire@2024: cxxstd=20", when="+umpire")
    depends_on("camp", when="+raja")
    depends_on("caliper~mpi", when="+caliper")

    # NVCC supports C++20 starting with CUDA 12.
    depends_on("cuda@12:", when="+cuda")
    for dependency in ("hipblas", "hipsolver", "hipsparse", "rocblas", "rocsolver"):
        depends_on(dependency, when="+rocm")
        for target in ROCmPackage.amdgpu_targets:
            depends_on(
                dependency + " amdgpu_target=" + target,
                when="+rocm amdgpu_target=" + target,
            )

    depends_on("hipfft+rocm", when="+rocm+fft")
    for target in ROCmPackage.amdgpu_targets:
        depends_on("hipfft amdgpu_target=" + target, when="+rocm+fft amdgpu_target=" + target)

    conflicts("+cuda", when="+rocm", msg="Select either CUDA or ROCm")
    conflicts("cuda_arch=none", when="+cuda", msg="Select a CUDA architecture")
    conflicts("%gcc@:9", msg="BoBa requires a C++20 compiler")
    conflicts("%clang@:9", msg="BoBa requires a C++20 compiler")

    for dependency in ("raja", "umpire", "caliper"):
        for backend in ("cuda", "rocm"):
            depends_on(dependency + "+" + backend, when="+" + dependency + "+" + backend)
            depends_on(dependency + "~" + backend, when="+" + dependency + "~" + backend)
        for arch in CudaPackage.cuda_arch_values:
            depends_on(
                dependency + " cuda_arch=" + arch,
                when="+" + dependency + "+cuda cuda_arch=" + arch,
            )
        for target in ROCmPackage.amdgpu_targets:
            depends_on(
                dependency + " amdgpu_target=" + target,
                when="+" + dependency + "+rocm amdgpu_target=" + target,
            )

    def cmake_args(self):
        spec = self.spec
        build_tests = self.run_tests or "+tests" in spec
        args = [
            self.define("BLT_SOURCE_DIR", spec["blt"].prefix),
            self.define("BLT_CXX_STD", "c++" + spec.variants["cxxstd"].value),
            self.define_from_variant("CMAKE_CXX_STANDARD", "cxxstd"),
            self.define("CMAKE_CXX_STANDARD_REQUIRED", True),
            self.define("CMAKE_POSITION_INDEPENDENT_CODE", True),
            self.define_from_variant("BUILD_SHARED_LIBS", "shared"),
            self.define_from_variant("ENABLE_OPENMP", "openmp"),
            self.define_from_variant("ENABLE_CUDA", "cuda"),
            self.define_from_variant("ENABLE_HIP", "rocm"),
            self.define("ENABLE_MPI", False),
            self.define("BOBA_ENABLE_MPI", False),
            self.define("ENABLE_TESTS", build_tests),
            self.define("BOBA_ENABLE_TESTS", build_tests),
            self.define("ENABLE_EXAMPLES", False),
            self.define("BOBA_ENABLE_EXAMPLES", False),
            self.define("ENABLE_TUTORIALS", False),
            self.define("BOBA_ENABLE_TUTORIALS", False),
            self.define("ENABLE_BENCHMARKS", False),
            self.define("BOBA_ENABLE_BENCHMARKS", False),
            self.define("ENABLE_DOCS", False),
            self.define("BOBA_ENABLE_KOKKOS", False),
            self.define("BOBA_ENABLE_METAL", False),
            self.define("BOBA_EIGEN_TENSOR", True),
            self.define("BOBA_CUTENSOR", False),
            self.define("BOBA_HIPTENSOR", False),
            self.define("ENABLE_CUTENSOR", False),
            self.define("ENABLE_HIPTENSOR", False),
            self.define("BOBA_HIP_LIBS", "+rocm" in spec),
            self.define("BOBA_ENABLE_CUFFT", "+cuda" in spec and "+fft" in spec),
            self.define("BOBA_ENABLE_HIPFFT", "+rocm" in spec and "+fft" in spec),
            self.define("BOBA_EXTERNAL_BLT", True),
        ]

        for dependency, option, enabled in (
            ("eigen", "EIGEN", True),
            ("fmt", "FMT", True),
            ("hdf5", "HDF5", "+hdf5" in spec),
            ("raja", "RAJA", "+raja" in spec),
            ("umpire", "UMPIRE", "+umpire" in spec),
            ("camp", "CAMP", "+raja" in spec),
            ("caliper", "CALIPER", "+caliper" in spec),
        ):
            args.append(self.define("BOBA_ENABLE_" + option, enabled))
            args.append(self.define("BOBA_EXTERNAL_" + option, True))
            if enabled:
                args.append(self.define(option + "_DIR", spec[dependency].prefix))

        # HDF5 can export ZLIB::ZLIB even when BoBa's +zlib is not requested.
        use_zlib = "+zlib" in spec or ("+hdf5" in spec and "zlib-api" in spec["hdf5"])
        args.append(self.define("BOBA_ENABLE_ZLIB", use_zlib))
        if use_zlib:
            args.append(self.define("ZLIB_ROOT", spec["zlib-api"].prefix))

        if "+cuda" in spec:
            cuda_root = spec["cuda"].prefix
            args.extend(
                [
                    self.define("CUDAToolkit_ROOT", cuda_root),
                    self.define("CUDA_TOOLKIT_ROOT_DIR", cuda_root),
                    self.define("CMAKE_CUDA_COMPILER", join_path(cuda_root, "bin", "nvcc")),
                    self.define("CMAKE_CUDA_HOST_COMPILER", self.compiler.cxx),
                    self.define_from_variant("CMAKE_CUDA_STANDARD", "cxxstd"),
                    self.define("CMAKE_CUDA_STANDARD_REQUIRED", True),
                    self.define_from_variant("CMAKE_CUDA_ARCHITECTURES", "cuda_arch"),
                    self.define("CUDA_ARCH", "sm_" + spec.variants["cuda_arch"].value[0]),
                    self.define("CUDA_SEPARABLE_COMPILATION", True),
                    self.define("CMAKE_CUDA_SEPARABLE_COMPILATION", True),
                ]
            )

        if "+rocm" in spec:
            hip_root = spec["hip"].prefix
            args.extend(
                [
                    self.define("HIP_ROOT_DIR", hip_root),
                    self.define("HIP_PATH", hip_root),
                    self.define("ROCM_ROOT_DIR", hip_root),
                    self.define("ROCM_PATH", hip_root),
                    self.define("hip_DIR", join_path(hip_root, "lib", "cmake", "hip")),
                    self.define(
                        "CMAKE_HIP_COMPILER",
                        join_path(spec["llvm-amdgpu"].prefix, "bin", "amdclang++"),
                    ),
                    self.define("CMAKE_HIP_COMPILER_ROCM_ROOT", hip_root),
                    self.define_from_variant("CMAKE_HIP_STANDARD", "cxxstd"),
                    self.define("CMAKE_HIP_STANDARD_REQUIRED", True),
                    self.define_from_variant("CMAKE_HIP_ARCHITECTURES", "amdgpu_target"),
                    self.define_from_variant("BLT_ROCM_ARCH", "amdgpu_target"),
                    self.define_from_variant("AMDGPU_TARGETS", "amdgpu_target"),
                    self.define_from_variant("GPU_TARGETS", "amdgpu_target"),
                ]
            )
            for dependency in ("hipblas", "hipsolver", "hipsparse", "rocblas", "rocsolver"):
                args.append(self.define(dependency.upper() + "_DIR", spec[dependency].prefix))
            if "+fft" in spec:
                args.append(self.define("HIPFFT_DIR", spec["hipfft"].prefix))

        return args

    def setup_dependent_build_environment(self, env, dependent_spec):
        env.append_flags("CXXFLAGS", "-std=c++" + self.spec.variants["cxxstd"].value)

    def setup_run_environment(self, env):
        env.set("BOBA_DIR", join_path(self.prefix, "share", "boba", "cmake"))
