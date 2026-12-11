# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

import platform

from spack_repo.builtin.build_systems.cmake import CMakePackage, generator
from spack_repo.builtin.build_systems.cuda import CudaPackage
from spack_repo.builtin.build_systems.rocm import ROCmPackage

from spack.package import *


class ArcaneFramework(CMakePackage, CudaPackage, ROCmPackage):
    """Arcane Framework"""

    homepage = "https://arcaneframework.github.io"

    maintainers("grospelliergilles")
    license("Apache-2.0")

    url = "https://github.com/arcaneframework/framework/releases/download/arcane-v4.1.16.0/framework-4.1.16.0.src.tar.gz"
    git = "https://github.com/arcaneframework/framework.git"

    version("4.2.5.0", sha256="ad8bd48c6178460a0dfdf8a3bc9acdd7001411ecd42e8ba31368932bd5fc35e9")
    version("4.1.16.0", sha256="094fbddacbda9d44a2344b472ec28574918f824d14d68fd573608b99650359db")

    def url_for_version(self, version):
        return f"https://github.com/arcaneframework/framework/releases/download/arcane-v{version}/framework-{version}.src.tar.gz"

    generator("ninja")

    # At the moment we are only testing linux
    requires("platform=linux", msg="ArcaneFramework is only available for linux")

    variant(
        "build_mode",
        default="Release",
        description="Arccore build mode",
        values=("Debug", "Check", "Release"),
    )

    variant("arcane", default=False, description="Compile the component 'Arcane'")
    variant("alien", default=False, description="Compile the component 'Alien'")
    variant("mpi", default=False, description="Use MPI")

    variant("hdf5", default=False, when="+arcane", description="HDF5 IO")
    variant("tbb", default=False, description="Use Intel TBB")
    variant("dotnet_wrapper", default=False, when="+arcane", description=".Net wrappers")

    variant("med", default=False, when="+arcane", description="Salome MED support")
    variant("otf2", default=False, when="+arcane", description="OTF2 library support")
    variant("mkl", default=False, when="+alien", description="Use Intel MKL")

    variant("lz4", default=False, when="+arcane", description="Add support for lz4 compression")
    variant(
        "bzip2", default=False, when="+arcane", description="Add support for bzip2 compression"
    )
    variant("zstd", default=False, when="+arcane", description="Add support for zstd compression")

    variant("parmetis", default=False, when="+arcane", description="Use ParMetis partitioner")
    variant("scotch", default=False, when="+arcane", description="Use (PT-)Scotch partitioner")
    variant("zoltan", default=False, when="+arcane", description="Use Zoltan partitioner")

    variant("libunwind", default=False, when="+arcane", description="Back trace with libUnwind")
    variant("hwloc", default=False, when="+arcane", description="hwloc support")

    variant("udunits", default=False, when="+arcane", description="Udunits")
    variant("papi", default=False, when="+arcane", description="PAPI counters")

    variant("build_tests", default=False, when="+arcane", description="Compile tests")

    variant(
        "cuda_clang",
        default=False,
        when="+cuda",
        description="Use clang (instead of nvcc) to compile CUDA code",
    )

    with default_args(type="build"):
        depends_on("cxx")
        depends_on("c", when="+arcane")
        depends_on("c", when="+alien")
        depends_on("fortran", when="+alien")
        depends_on("cmake@3.26:")
        depends_on("swig@4:", when="+dotnet_wrapper")
        depends_on("swig@:4.4", when="@:4.1 +dotnet_wrapper")

    # Hack to only add 'dotnet-core-sdk' because 'spack audit' can not
    # find a valid 'dotnet-core-sdk' version on macos or windows.
    if platform.system() == "Linux":
        depends_on("dotnet-core-sdk", when="+arcane", type=("build", "link", "run"))
        depends_on("dotnet-core-sdk", when="+alien", type=("build", "link", "run"))

    # TODO: handle the dependencies of this variant
    depends_on("blas", when="+alien")
    depends_on("boost +program_options", when="+alien")
    depends_on("eigen", when="+alien")

    # TODO: Handle variants for alien standalone and alien with arcane
    # For example, alien standalone does not depend on 'libxml2'
    depends_on("libxml2", when="+arcane")
    depends_on("libxml2", when="+alien")

    depends_on("glib")
    depends_on("mpi@3.1:", when="+mpi")
    depends_on("hdf5@1.10:", when="+hdf5")
    depends_on("intel-tbb@2021:", when="+tbb")
    depends_on("mkl", when="+mkl")
    depends_on("bzip2", when="+bzip2")
    depends_on("lz4", when="+lz4")
    depends_on("zstd", when="+zstd")
    depends_on("med", when="+med")
    depends_on("otf2", when="+otf2")

    depends_on("parmetis@4:", when="+parmetis")
    depends_on("scotch +mpi -metis +int64", when="+scotch")
    depends_on("zoltan +mpi -parmetis -fortran", when="+zoltan~trilinos")

    depends_on("libunwind", when="+libunwind")
    depends_on("udunits", when="+udunits")
    depends_on("hwloc", when="+hwloc")
    depends_on("papi", when="+papi")

    conflicts("+parmetis", when="~mpi")
    conflicts("+zoltan", when="~mpi")
    conflicts("+scotch", when="~mpi")
    conflicts("+med", when="~hdf5")
    conflicts("+otf2", when="~mpi")
    conflicts("+hypre", when="~mpi")
    conflicts("+trilinos", when="~mpi")
    conflicts("+petsc", when="~mpi")
    conflicts("+hypre", when="~arcane ~alien")
    conflicts("%gcc@:10")
    conflicts("%clang@:15")
    conflicts("build_type=MinSizeRel", when="+arcane")
    conflicts("+alien", when="~mpi")

    # To be moved
    # For Aleph
    variant("hypre", default=False, description="hypre linear solver (for Aleph)")
    depends_on("hypre", when="+hypre")
    variant(
        "trilinos", default=False, when="+arcane", description="Trilinos linear solver (for Aleph)"
    )
    depends_on("trilinos +aztec+ml+ifpack", when="+trilinos")
    depends_on("trilinos +zoltan", when="+zoltan+trilinos")
    variant("petsc", default=False, when="+arcane", description="PETSc linear solver (for Aleph)")
    depends_on("petsc +mpi", when="+petsc")

    depends_on("cuda@12:", when="+cuda")
    depends_on("cuda@12.4:", when="@4.2: +cuda")
    depends_on("hip@6.3:", when="+rocm")
    depends_on("rocprim", when="+rocm")
    depends_on("hipcub", when="@4.2.5: +rocm")
    conflicts("+cuda", when="+rocm")

    depends_on("llvm@19: +clang", when="+cuda_clang")
    # Clang 19 needs CUDA 12.4 or later to build Arcane, and CMake calls the
    # fatbinary of CUDA with an option removed in CUDA 13
    depends_on("cuda@12.4:12", when="+cuda_clang")

    # The samples are compiled by the user, outside of Spack
    filter_compiler_wrappers("ArcaneCompilerConfig.cmake", relative_root="samples")

    def build_required(self):
        to_cmake = {
            "mpi": "MPI",
            "hdf5": "HDF5",
            "bzip2": "BZip2",
            "zstd": "zstd",
            "lz4": "LZ4",
            "med": "MEDFile",
            "tbb": "TBB",
            "mkl": "MKL",
            "otf2": "Otf2",
            "cuda": "CUDAToolkit",
            "rocm": "Hip",
            "parmetis": "Parmetis",
            "scotch": "PTScotch",
            "zoltan": "Zoltan",
            "libunwind": "LibUnwind",
            "udunits": "Udunits",
            "hwloc": "HWLoc",
            "papi": "Papi",
            "hypre": "Hypre",
            "trilinos": "TrilinosAleph",
            "petsc": "PETSc",
            "dotnet_wrapper": ["SWIG", "CoreClrEmbed"],
        }
        required = [
            v if isinstance(v, str) else ";".join(v)
            for k, v in to_cmake.items()
            if self.spec.satisfies("+" + k)
        ]
        # The tests of Arcane 4.2 need Neo
        if self.spec.satisfies("@4.2: +build_tests"):
            required.append("Neo")
        return ";".join(required)

    def setup_build_environment(self, env: EnvironmentModifications) -> None:
        if self.spec.satisfies("+rocm"):
            # Arcane includes these header-only libraries without looking for
            # them. CMake reads HIPFLAGS, where the hip package also puts its
            # own flags.
            hip_deps = ["rocprim"]
            if self.spec.satisfies("@4.2.5:"):
                hip_deps.append("hipcub")
            for dep in hip_deps:
                env.append_flags("HIPFLAGS", f"-I{self.spec[dep].prefix.include}")

    def cmake_args(self):
        args = [
            self.define("BUILD_SHARED_LIBS", True),
            self.define("ARCANE_BUILD_WITH_SPACK", True),
            self.define("ARCANE_NO_DEFAULT_PACKAGE", True),
            self.define("ARCANE_DISABLE_DEPRECATED_WARNINGS", "TRUE"),
            self.define_from_variant("ARCCORE_USE_MPI", "mpi"),
            self.define_from_variant("ARCCORE_ENABLE_TBB", "tbb"),
            self.define_from_variant("ARCCORE_BUILD_MODE", "build_mode"),
            self.define_from_variant("ARCANE_ENABLE_TESTS", "build_tests"),
        ]
        if self.spec.satisfies("+arcane"):
            args += [self.define_from_variant("ARCANE_ENABLE_DOTNET_WRAPPER", "dotnet_wrapper")]
        # List of components to build
        components_to_build = "Arccore"
        if "+arcane" in self.spec:
            components_to_build = components_to_build + ";" + "Arcane"
        if "+alien" in self.spec:
            components_to_build = components_to_build + ";" + "Alien"
        args.append(self.define("ARCANEFRAMEWORK_BUILD_COMPONENTS", components_to_build))

        default_partitioner = "Auto"
        args.append(self.define("ARCANE_DEFAULT_PARTITIONER", default_partitioner))
        args.append(self.define("ARCANE_REQUIRED_PACKAGE_LIST", self.build_required()))

        if "+alien" in self.spec:
            args.append(self.define("ALIEN_DEFAULT_OPTIONS", False))
            args.append(self.define_from_variant("ALIEN_PLUGIN_HYPRE", "hypre"))

        if "+rocm" in self.spec:
            args.append(self.define("ARCANE_ACCELERATOR_MODE", "ROCM"))
            amd_arch = self.spec.variants["amdgpu_target"].value
            if amd_arch:
                args.append(self.define("CMAKE_HIP_ARCHITECTURES", ";".join(amd_arch)))
        elif "+cuda" in self.spec:
            args.append(self.define("ARCANE_ACCELERATOR_MODE", "CUDA"))
            # Experimental: use clang to compile CUDA code
            if "+cuda_clang" in self.spec:
                args.append(
                    self.define(
                        "CMAKE_CUDA_COMPILER", join_path(self.spec["llvm"].prefix.bin, "clang++")
                    )
                )

            cuda_arch = self.spec.variants["cuda_arch"].value
            if not self.spec.satisfies("cuda_arch=none"):
                args.append(self.define("CMAKE_CUDA_ARCHITECTURES", ";".join(cuda_arch)))

        return args
