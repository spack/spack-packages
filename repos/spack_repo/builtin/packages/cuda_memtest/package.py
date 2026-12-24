# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack_repo.builtin.build_systems.cuda import CudaPackage
from spack_repo.builtin.build_systems.rocm import ROCmPackage

from spack.package import *


class CudaMemtest(CMakePackage, CudaPackage, ROCmPackage):
    """Maintained and updated fork of cuda_memtest.

    original homepage: http://sourceforge.net/projects/cudagpumemtest .

    This software tests GPU memory for hardware errors and soft errors
    using CUDA or HIP. (The upstream OpenCL sources are unmaintained and
    are not built by upstream's CMake.)
    """

    homepage = "https://github.com/ComputationalRadiationPhysics/cuda_memtest"
    git = "https://github.com/ComputationalRadiationPhysics/cuda_memtest.git"

    maintainers("ax3l")

    # University of Illinois/NCSA Open Source License (see upstream README)
    license("NCSA")

    # Tracks upstream's default branch ("dev"). The name "master" is kept so that
    # existing "cuda-memtest@master" references keep working.
    # TODO: add a commit-pinned (or tagged, if upstream has any) version
    # for reproducible builds.
    version("master", branch="dev")

    # CUDA is the default backend, as upstream (CUDA_MEMTEST_BACKEND=cuda).
    # CudaPackage defaults to ~cuda, so override it here.
    variant("cuda", default=True, description="Build with the CUDA backend")

    depends_on("cxx", type="build")

    # Prefer current upstream requirement
    depends_on("cmake@3.22:", type="build")

    # Exactly one backend: CUDA_MEMTEST_BACKEND is "cuda" or "hip"
    conflicts("+cuda", when="+rocm", msg="Select only one of +cuda and +rocm")
    conflicts("~cuda", when="~rocm", msg="Select one backend: +cuda or +rocm")
    conflicts("cuda_arch=none", when="+cuda", msg="Please specify cuda_arch")
    # (ROCmPackage already conflicts with amdgpu_target=none when +rocm)

    # Upstream only warns outside of HIP 5.2 - 6.1, so no upper bound here.
    depends_on("cuda", when="+cuda", type=("build", "link", "run"))
    depends_on("hip@5.2:", when="+rocm", type=("build", "link", "run"))

    # NVML (GPU temperature monitoring) is not a variant: upstream's CMake
    # enables it automatically when the CUDA toolkit provides CUDA::nvml, and
    # silently builds without it otherwise (look for "nvml found" in the log).

    def cmake_args(self):
        args = [
            self.define("CUDA_MEMTEST_ENABLE_OPENCL", False),
        ]
        if self.spec.satisfies("+cuda"):
            args.append(self.define("CUDA_MEMTEST_BACKEND", "cuda"))
            args.append(self.builder.define_cuda_architectures(self))
        else:
            args.append(self.define("CUDA_MEMTEST_BACKEND", "hip"))
            args.append(self.builder.define_hip_architectures(self))
        return args
