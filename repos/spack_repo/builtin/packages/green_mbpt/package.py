# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack_repo.builtin.build_systems.cuda import CudaPackage

from spack.package import *


class GreenMbpt(CMakePackage, CudaPackage):
    """GreenMbpt (green-mbpt) provides weak-coupling perturbation expansion and self-energy
    embedding solvers for electronic-structure simulations using Green's function methods.
    """

    # Homepage and source
    homepage = "https://www.green-phys.org"
    url = "https://github.com/Green-Phys/green-mbpt/archive/refs/tags/v0.3.1.tar.gz"

    # Maintainers and License info
    maintainers("egull", "gauravharsha")
    license("MIT", checked_by="egull")

    # Versions and checksums
    version("1.1.0", sha256="c9231682c29cd477a76b580c305249bf6a013b2819cb040cee6ed872ebf73c66")
    version("1.0.0", sha256="cad56c46a1297088f3c484605b7d1dda36b6a7d80bc401d18fe9f7a4ad51acdc")
    version(
        "0.3.2-patch1",
        sha256="d8406553cc19ffb75e4bf626427a1c1c63338930fbd678f6d0ee84032945f985",
        url="https://github.com/Green-Phys/green-mbpt/archive/refs/tags/0.3.2-patch1.tar.gz",
    )
    version("0.3.1", sha256="a7f80bf722fefeb275f66d348c3e756ac0e29b8dd3b67376696587b66e338521")
    version(
        "0.3.0",
        sha256="181873fa442831d21662cf38c15f30ae97d89c07c5256d45232774a5c072574d",
        deprecated=True,
    )  # Known issues, use v0.3.1+

    # Variant for CUDA Kernels
    variant("cuda", default=False, description="Enable CUDA support (requires CUDAToolkit >= 12)")
    conflicts(
        "cuda_arch=none",
        when="+cuda",
        msg="A value for cuda_arch must be specified. Add cuda_arch=XX."
        "Visit https://developer.nvidia.com/cuda-gpus to find out the architecture of your GPU."
        "You can also run `nvidia-smi` on the compute nodes if the NVIDIA drivers are installed.",
    )

    # Build system dependency
    depends_on("cmake@3.27:", type="build")
    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("git", type="build")

    # Other dependencies
    depends_on("mpi")
    depends_on("eigen@3.4.0:")
    # The eigen upper bound was a precaution for untested newer releases; it is
    # only kept for @:1.0.0. @1.1.0: builds against newer eigen as well.
    depends_on("eigen@:4.9.0", when="@:1.0.0")
    depends_on("hdf5@1.10.0: ~mpi+hl")
    depends_on("blas")

    # From @1.1.0 the SEET embedding workflow drives the external ed_solver,
    # which ships in the separate green-seet-solvers package. It is a separate
    # executable invoked at runtime (not linked), so this is a run dependency.
    depends_on("green-seet-solvers", type="run", when="@1.1.0:")
    # green-mbpt@1.1.0's SEET embedding misbehaves against an MPI-enabled
    # ed_solver, so pin the solver to its serial (~mpi) build for that release.
    # green-seet-solvers itself stays mpi-agnostic; this only constrains the
    # edge, and prevents an already-installed +mpi solver from being reused here.
    depends_on("green-seet-solvers~mpi", type="run", when="@1.1.0")

    # CUDA variant dependency
    depends_on("cuda@12:12.9", when="+cuda")

    def cmake_args(self):
        args = []
        # Tell CMake to use Spack's MPI wrappers
        mpi = self.spec["mpi"]
        args.append(self.define("CMAKE_C_COMPILER", mpi.mpicc))
        args.append(self.define("CMAKE_CXX_COMPILER", mpi.mpicxx))
        args.append(self.define("Build_Tests", "OFF"))  # Disable building tests by default
        if "+cuda" in self.spec:
            args.append(self.define("CUSTOM_KERNELS", "https://github.com/Green-Phys/green-gpu"))
            args.append(self.define("GPU_ARCHS", self.spec.variants["cuda_arch"].value[0]))
        return args

    def setup_run_environment(self, env):
        # Set environment variable for GreenMbpt
        env.set("GREENMBPT_ROOT", self.prefix)
