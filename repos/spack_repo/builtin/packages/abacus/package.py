# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems import cmake
from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack_repo.builtin.build_systems.cuda import CudaPackage

from spack.package import *


class Abacus(CMakePackage, CudaPackage):
    """ABACUS (Atomic-orbital Based Ab-initio Computation at UStc)
    is an open-source computer code package aiming
    for large-scale electronic-structure simulations
    from first principles"""

    homepage = "https://abacus.deepmodeling.com/"
    url = "https://github.com/deepmodeling/abacus-develop/archive/refs/tags/v3.9.0.27.tar.gz"
    git = "https://github.com/deepmodeling/abacus-develop.git"

    maintainers("bitllion")

    license("LGPL-3.0-or-later")

    version("develop", branch="develop")
    version(
        "3.11.0-beta15",
        sha256="0a111f120636458bb82db7c35e465810107a7a716890d49bb0f962f61cca2747",
    )
    # Version 3.10.1 is an "LTS" release that predates 3.9.0.19. Unfortunately,
    # the LTS branch is now less robust than development branch due to lack of
    # backport mechanism, so 3.9.0.27 is currently choosen as preferred.
    version("3.10.1", sha256="06873eba8a4e0bc085177a6580455b28e4b62ea8a18f8afe71a02105756d91a0")
    version(
        "3.9.0.27",
        sha256="066128d48517373b7b6d4d841f6bf2d8ceff94ae8c175ab089ff482b40789008",
        preferred=True,
    )
    version("3.9.0.19", sha256="c985af3d8ac6edb5767b7a094ac2fd2e0ea70b46cf353cd5a4b60096b289939d")

    build_system("cmake")

    variant("mpi", default=True, description="Enable MPI support")
    variant("openmp", default=True, description="Enable OpenMP support")
    variant("lcao", default=True, description="Enable LCAO algorithm")
    variant(
        "cusolvermp",
        default=False,
        description="Enable cuSOLVERMp and cuBLASMp for distributed GPU linear algebra",
        when="@3.11: +cuda +mpi +lcao platform=linux",
    )
    variant("elpa", default=True, description="Enable ELPA support", when="+mpi")
    variant("libxc", default=True, description="Enable LibXC support")
    variant("libri", default=False, description="Enable LibRI support", when="+mpi +lcao")
    variant("dftd4", default=False, description="Enable DFT-D4 support", when="@3.11:")
    variant("plumed", default=False, description="Enable PLUMED support", when="@3.11:")
    variant("pexsi", default=False, description="Enable PEXSI support", when="+mpi +lcao")
    variant("json", default=False, description="Enable JSON output support", when="@3.11:")

    # GPU support in this recipe uses the current CMake interface.
    conflicts("@:3.10", when="+cuda", msg="This recipe supports CUDA for ABACUS 3.11 and newer")

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("fortran", type="build")
    depends_on("cmake@3.16:", type="build")
    depends_on("cmake@3.18:", when="@3.11:", type="build")
    depends_on("cuda@11:", when="+cuda")

    depends_on("blas")
    depends_on("lapack")

    depends_on("mpi", when="+mpi")
    depends_on("scalapack", when="+mpi")

    depends_on("fftw precision=float,double +openmp", when="+openmp")
    depends_on("fftw precision=float,double ~openmp", when="~openmp")
    depends_on("elpa +mpi +openmp", when="+elpa +openmp")
    depends_on("elpa +mpi ~openmp", when="+elpa ~openmp")

    depends_on("libxc@5.1.7:", when="+libxc")
    depends_on("dftd4@4.3: build_system=cmake", when="+dftd4")
    depends_on("plumed@2:", when="+plumed")
    depends_on("libri", when="+libri")
    depends_on("libcomm", when="+libri")

    with when("+cuda"):
        # Without an explicit architecture NCCL can force the solver to drop MPI.
        conflicts("cuda_arch=none", msg="Specify cuda_arch for ABACUS CUDA builds.")
        requires(
            "^[virtuals=mpi] openmpi +cuda",
            "^[virtuals=mpi] mpich +cuda",
            "^[virtuals=mpi] cray-mpich +cuda",
            when="+mpi",
            policy="one_of",
            msg="ABACUS with CUDA and MPI requires a CUDA-aware MPI implementation.",
        )
        # ABACUS uses MPI to initialize NCCL communicators.
        depends_on("nccl +cuda", when="+mpi")
        depends_on("cusolvermp@0.9: +cuda", when="+cusolvermp")
        depends_on("cublasmp@0.9.1: +cuda", when="+cusolvermp")
        depends_on("elpa +cuda", when="+elpa")
        depends_on("libxc@7.1: +cuda build_system=cmake", when="+libxc")
        depends_on("libri@0.3: +cuda", when="+libri")
        depends_on("libddla@0.0.7: +cuda", when="+libri")
        for cuda_arch in CudaPackage.cuda_arch_values:
            with when(f"cuda_arch={cuda_arch}"):
                depends_on(f"libddla cuda_arch={cuda_arch}", when="+libri")
                depends_on(f"libxc cuda_arch={cuda_arch}", when="+libxc")
                depends_on(f"elpa cuda_arch={cuda_arch}", when="+elpa")
                depends_on(f"nccl cuda_arch={cuda_arch}", when="+mpi")
                depends_on(f"cusolvermp cuda_arch={cuda_arch}", when="+cusolvermp")
                depends_on(f"cublasmp cuda_arch={cuda_arch}", when="+cusolvermp")

    # Older releases require Cereal for LCAO builds
    # Current versions use it only with LibRI
    depends_on("cereal", when="@:3.10 +lcao")
    depends_on("cereal", when="@3.11: +libri")
    depends_on("pexsi@2.0:", when="+pexsi")
    depends_on("nlohmann-json@3.12:", when="+json")


class CMakeBuilder(cmake.CMakeBuilder):
    def cmake_args(self):
        spec = self.spec
        args = [
            self.define("GIT_SUBMODULE", False),
            self.define("ENABLE_FLOAT_FFTW", True),
            self.define_from_variant("ENABLE_MPI", "mpi"),
            self.define_from_variant("ENABLE_LCAO", "lcao"),
            self.define_from_variant("ENABLE_PEXSI", "pexsi"),
            self.define_from_variant("ENABLE_LIBXC", "libxc"),
            self.define_from_variant("ENABLE_LIBRI", "libri"),
            self.define_from_variant("USE_CUDA", "cuda"),
        ]

        if spec.satisfies("@3.11:"):
            args += [
                self.define_from_variant("ENABLE_OPENMP", "openmp"),
                self.define_from_variant("ENABLE_ELPA", "elpa"),
                self.define_from_variant("ENABLE_DFTD4", "dftd4"),
                self.define_from_variant("ENABLE_PLUMED", "plumed"),
                self.define_from_variant("ENABLE_JSON", "json"),
                self.define("ENABLE_CUSOLVERMP", False),
                self.define("ENABLE_CUBLASMP", False),
            ]

        if "+cuda" in spec:
            args += [
                self.define_from_variant("USE_CUDA_MPI", "mpi"),
                self.define_from_variant("ENABLE_NCCL_PARALLEL_DEVICE", "mpi"),
                self.define_from_variant("ENABLE_LIBRI_GPU", "libri"),
                self.define_from_variant("ENABLE_LIBXC_CUDA", "libxc"),
                self.define("CUDAToolkit_ROOT", spec["cuda"].prefix),
                self.define("CMAKE_CUDA_COMPILER", spec["cuda"].prefix.bin.nvcc),
                self.define_from_variant("CMAKE_CUDA_ARCHITECTURES", "cuda_arch"),
            ]

            if "+libri" in spec:
                args.append(self.define("DDLA_ROOT", spec["libddla"].prefix))
            if "+mpi" in spec:
                args.append(self.define("NCCL_PATH", spec["nccl"].prefix))
            if "+cusolvermp" in spec:
                args += [
                    self.define("ENABLE_CUSOLVERMP", True),
                    self.define("ENABLE_CUBLASMP", True),
                    self.define("CAL_CUSOLVERMP_PATH", spec["cusolvermp"].prefix),
                    self.define("CUBLASMP_PATH", spec["cublasmp"].prefix),
                ]

        if spec.satisfies("+libri"):
            args += [
                self.define("LIBRI_DIR", spec["libri"].prefix),
                self.define("LIBCOMM_DIR", spec["libcomm"].prefix),
            ]

        if spec.satisfies("@:3.10"):
            args += [
                self.define_from_variant("USE_OPENMP", "openmp"),
                self.define_from_variant("USE_ELPA", "elpa"),
            ]
        return args
