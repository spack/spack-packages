# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack_repo.builtin.build_systems.cuda import CudaPackage
from spack_repo.builtin.build_systems.rocm import ROCmPackage

from spack.package import *


class GGMLPackageBase(CMakePackage, CudaPackage, ROCmPackage):
    variant("shared", default=True, description="build shared libraries")
    variant("cpu", default=True, description="build CPU backend")
    variant("blas", default=True, description="build BLAS backend")
    variant("openmp", default=True, description="build OpenMP backend", when="platform=linux")
    variant("openmp", default=False, description="build OpenMP backend", when="platform=darwin")
    variant("cuda", default=False, description="build CUDA backend")
    variant("rocm", default=False, description="build HIP backend")
    variant("rccl", default=False, description="Use ROCm Collective Comm. Library", when="+rocm")
    variant("metal", default=True, description="build Metal backend", when="platform=darwin")
    variant("rpc", default=False, description="build with RPC support")

    depends_on("c", type="build")
    depends_on("cxx", type="build")

    depends_on("git", type="build")

    depends_on("blas", when="+blas")
    # ggml-blas uses pkg-config to find the BLAS headers (except for Apple Accelerate)
    depends_on("pkgconfig", type="build", when="+blas")
    depends_on("llvm-openmp", when="+openmp platform=darwin %apple-clang")

    depends_on("hip@6.1:", when="+rocm")
    depends_on("hipblas", when="+rocm")
    depends_on("rocblas", when="+rocm")
    depends_on("rccl", when="+rocm")

    depends_on("nccl", when="+cuda")

    def cmake_args(self):
        args = [
            self.define_from_variant("BUILD_SHARED_LIBS", "shared"),
            self.define_from_variant("GGML_CPU", "cpu"),
            self.define_from_variant("GGML_BLAS", "blas"),
            self.define_from_variant("GGML_OPENMP", "openmp"),
            self.define_from_variant("GGML_CUDA", "cuda"),
            self.define_from_variant("GGML_HIP", "rocm"),
            self.define_from_variant("GGML_METAL", "metal"),
            self.define_from_variant("GGML_RPC", "rpc"),
        ]

        if self.spec.satisfies("+blas"):
            if self.spec.satisfies("%blas=openblas"):
                blas_vendor = "OpenBLAS"
            elif self.spec.satisfies("%blas=intel-oneapi-mkl"):
                blas_vendor = "Intel"
            elif self.spec.satisfies("%blas=veclibfort"):
                blas_vendor = "Apple"
            else:
                blas_vendor = "Generic"
            args.append(self.define("GGML_BLAS_VENDOR", blas_vendor))

        if self.spec.satisfies("+cuda"):
            args.append(self.define("CMAKE_CUDA_COMPILER", f"{self.spec['cuda'].prefix}/bin/nvcc"))
            args.append(self.define("GGML_CUDA_GRAPHS", "ON"))
            args.append(self.define("GGML_CUDA_NCCL", "ON"))
            if not self.spec.satisfies("cuda_arch=none"):
                archs = self.spec.variants["cuda_arch"].value
                arch_str = ";".join(archs)
                args.append(self.define("CMAKE_CUDA_ARCHITECTURES", arch_str))

        if self.spec.satisfies("+rocm"):
            args.append(
                self.define(
                    "CMAKE_HIP_COMPILER", f"{self.spec['llvm-amdgpu'].prefix}/bin/amdclang++"
                )
            )
            args.append(self.define("GGML_HIP_RCCL", "ON"))
            if not self.spec.satisfies("amdgpu_target=none"):
                archs = self.spec.variants["amdgpu_target"].value
                arch_str = ";".join(archs)
                args.append(self.define("CMAKE_HIP_ARCHITECTURES", arch_str))
        return args


class Ggml(GGMLPackageBase):
    """Tensor library for machine learning"""

    homepage = "https://github.com/ggml-org/ggml"
    url = "https://github.com/ggml-org/ggml/archive/refs/tags/v1.2.0.tar.gz"
    git = "https://github.com/ggml-org/ggml.git"

    maintainers("rbberger")

    license("MIT")

    version("master", branch="master")
    version("1.2.0", sha256="ed0e3f032e719572b14b420f4c01b16ac3cc38e8164c2ed4e0f7ea126102db42")
    version("0.22.0", tag="v0.22.0", commit="34dc0e5589504286cb40e13cbdae4bf2b5b4071b")
    version("0.9.4", tag="v0.9.4", commit="72632094336524a9c809e129e8b1c52154543a5a")

    depends_on("hip@6.3:", when="@1.2:,master +rocm")
