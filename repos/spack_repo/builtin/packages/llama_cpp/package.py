# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

import os

from spack_repo.builtin.build_systems.cuda import CudaPackage
from spack_repo.builtin.build_systems.rocm import ROCmPackage
from spack_repo.builtin.packages.ggml.package import GGMLPackageBase

from spack.package import *


class LlamaCpp(GGMLPackageBase):
    """LLM inference in C/C++"""

    homepage = "https://github.com/ggml-org/llama.cpp"
    url = "https://github.com/ggml-org/llama.cpp/archive/refs/tags/v1.1.1.tar.gz"
    git = "https://github.com/ggml-org/llama.cpp.git"

    maintainers("rbberger", "alecbcs")

    license("MIT")

    version("master", branch="master")
    version("1.1.1", sha256="fc070bab744397dba8bff7caf1b14346ff6305418da6a456ac5b74e293e4ed7b")
    version("1.1.0", sha256="370603b8d973f4c02cd68ff2b815859c0f71878a57075cf2758015ceb7fc7990")
    version("1.0.0", sha256="3f5f750e36326aea4d65c7623e7d597a33e395d65f4d76e5e0532171f252532b")
    version("0.3.0", tag="v0.3.0", commit="c1d0e7a004015f23bc0233470b747b596f29b264")

    # Deprecating old git build versions so they are not chosen as the highest version number
    version(
        "7158",
        tag="b7158",
        commit="b3b03a7baf387cfeaf56641bd14c06dbd3d2fcf0",
        deprecated=True,
    )
    version(
        "7086",
        tag="b7086",
        commit="7aaeedc098a77e9323044187101db4f6b69988da",
        deprecated=True,
    )

    # curl was replaced with cpp-httplib within the stable releases
    variant("curl", default=True, description="use curl for model download", when="@7000:7999")
    variant("system_ggml", default=False, description="use external GGML library")
    variant("numactl", default=True, description="use numactl core binding option")

    depends_on("curl", when="+curl")
    depends_on("ggml", when="+system_ggml")
    depends_on("numactl", type="run", when="+numactl")
    depends_on("openssl")
    depends_on("pkgconfig", type="build")
    # 7158 and 7086 are build numbers, so the range must exclude them
    depends_on("hip@6.3:", when="@1.1:1,master +rocm")

    for v in ("cpu", "blas", "openmp", "cuda", "rocm", "metal", "rpc"):
        depends_on(f"ggml+{v}", when=f"+system_ggml +{v}")
        depends_on(f"ggml~{v}", when=f"+system_ggml ~{v}")

    for _flag in list(CudaPackage.cuda_arch_values):
        depends_on(f"ggml cuda_arch={_flag}", when=f"+cuda+system_ggml cuda_arch={_flag}")

    for _flag in ROCmPackage.amdgpu_targets:
        depends_on(f"ggml amdgpu_target={_flag}", when=f"+rocm+system_ggml amdgpu_target={_flag}")

    def cmake_args(self):
        args = [
            self.define_from_variant("LLAMA_USE_SYSTEM_GGML", "system_ggml"),
            self.define_from_variant("BUILD_SHARED_LIBS", "shared"),
            self.define_from_variant("LLAMA_USE_CURL", "curl"),
            self.define("LLAMA_OPENSSL", True),
            # disable fetching the web UI from Hugging Face at build time
            self.define("LLAMA_USE_PREBUILT_UI", False),
        ]

        if self.spec.satisfies("~system_ggml"):
            args.extend(super().cmake_args())
        return args

    def setup_run_environment(self, env: EnvironmentModifications) -> None:
        if os.path.exists(self.prefix.lib64):
            env.set("LLAMA_CPP_LIB_PATH", self.prefix.lib64)
        else:
            env.set("LLAMA_CPP_LIB_PATH", self.prefix.lib)
