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
    decompositions, plus tensor solvers and utilities."""

    homepage = "https://github.com/LLNL/BoBa"
    git = "https://github.com/LLNL/BoBa.git"

    maintainers("pguthrey")
    license("Apache-2.0 WITH LLVM-exception")

    version("main", branch="main", submodules=False)

    variant("shared", default=False, description="Build shared libraries")
    variant("openmp", default=False, description="Enable OpenMP")
    variant("hdf5", default=True, description="Enable HDF5 tensor I/O")
    variant("zlib", default=False, description="Find zlib for package dependencies")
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

    depends_on("hdf5 build_system=cmake", when="+hdf5")
    # A parallel HDF5's CMake package config runs find_package(MPI)
    depends_on("mpi", when="+hdf5 %hdf5+mpi")
    depends_on("zlib-api", when="+zlib")
    depends_on("umpire@2024: cxxstd=20", when="+umpire")
    depends_on("caliper~mpi", when="+caliper")

    # NVCC supports C++20 starting with CUDA 12.
    depends_on("cuda@12:", when="+cuda")

    rocm_libs = ("hipblas", "hipsolver", "hipsparse", "rocblas", "rocsolver")

    with when("+rocm"):
        for dep in rocm_libs:
            depends_on(dep)
        depends_on("hipfft+rocm", when="+fft")
        for target in ROCmPackage.amdgpu_targets:
            for dep in rocm_libs:
                depends_on(f"{dep} amdgpu_target={target}", when=f"amdgpu_target={target}")
            depends_on(f"hipfft amdgpu_target={target}", when=f"+fft amdgpu_target={target}")

    for dep in ("umpire", "caliper"):
        with when(f"+{dep}"):
            for backend in ("cuda", "rocm"):
                depends_on(f"{dep}+{backend}", when=f"+{backend}")
                depends_on(f"{dep}~{backend}", when=f"~{backend}")
            for arch in CudaPackage.cuda_arch_values:
                depends_on(f"{dep} cuda_arch={arch}", when=f"+cuda cuda_arch={arch}")
            for target in ROCmPackage.amdgpu_targets:
                depends_on(f"{dep} amdgpu_target={target}", when=f"+rocm amdgpu_target={target}")

    conflicts("+cuda", when="+rocm", msg="Select either CUDA or ROCm")
    conflicts("cuda_arch=none", when="+cuda", msg="Select a CUDA architecture")
    conflicts("%gcc@:9", msg="BoBa requires a C++20 compiler")
    conflicts("%clang@:9", msg="BoBa requires a C++20 compiler")

    def cmake_args(self):
        spec = self.spec
        args = [
            self.define("BLT_SOURCE_DIR", spec["blt"].prefix),
            self.define("BOBA_EXTERNAL_BLT", True),
            self.define_from_variant("BUILD_SHARED_LIBS", "shared"),
            self.define_from_variant("ENABLE_OPENMP", "openmp"),
            self.define_from_variant("ENABLE_CUDA", "cuda"),
            self.define_from_variant("ENABLE_HIP", "rocm"),
            self.define("ENABLE_TESTS", self.run_tests or spec.satisfies("+tests")),
            self.define("ENABLE_EXAMPLES", False),
            self.define("ENABLE_TUTORIALS", False),
            self.define("BOBA_ENABLE_FMT", True),
            self.define_from_variant("BOBA_ENABLE_HDF5", "hdf5"),
            self.define_from_variant("BOBA_ENABLE_UMPIRE", "umpire"),
            self.define_from_variant("BOBA_ENABLE_CALIPER", "caliper"),
            # The CMake package config of HDF5 refers to ZLIB::ZLIB
            self.define("BOBA_ENABLE_ZLIB", spec.satisfies("+zlib") or spec.satisfies("+hdf5")),
        ]

        # BoBa skips dependencies for which <NAME>_DIR is not set
        # and installs license files from missing submodules unless BOBA_EXTERNAL_<NAME> is set
        for dep in ("eigen", "fmt", "hdf5", "umpire", "caliper"):
            if spec.satisfies(f"%{dep}"):
                args.append(self.define(f"{dep.upper()}_DIR", spec[dep].prefix))
                args.append(self.define(f"BOBA_EXTERNAL_{dep.upper()}", True))

        if spec.satisfies("+cuda"):
            args += [
                self.define("CUDA_TOOLKIT_ROOT_DIR", spec["cuda"].prefix),
                self.define_from_variant("CMAKE_CUDA_ARCHITECTURES", "cuda_arch"),
                self.define("CUDA_ARCH", f"sm_{spec.variants['cuda_arch'].value[0]}"),
                self.define("CMAKE_CUDA_SEPARABLE_COMPILATION", True),
                self.define("CMAKE_CUDA_RESOLVE_DEVICE_SYMBOLS", True),
                self.define_from_variant("BOBA_ENABLE_CUFFT", "fft"),
                self.define("BOBA_CUTENSOR", False),
            ]

        if spec.satisfies("+rocm"):
            args += [
                self.define("ROCM_PATH", spec["hip"].prefix),
                self.define(
                    "CMAKE_HIP_COMPILER", spec["llvm-amdgpu"].prefix.bin.join("amdclang++")
                ),
                self.define("CMAKE_HIP_COMPILER_ROCM_ROOT", spec["hip"].prefix),
                self.define_from_variant("CMAKE_HIP_ARCHITECTURES", "amdgpu_target"),
                self.define_from_variant("GPU_TARGETS", "amdgpu_target"),
                self.define_from_variant("BOBA_ENABLE_HIPFFT", "fft"),
                self.define("BOBA_HIP_LIBS", True),
                self.define("BOBA_HIPTENSOR", False),
            ]
            args += [self.define(f"{dep.upper()}_DIR", spec[dep].prefix) for dep in self.rocm_libs]

        return args
