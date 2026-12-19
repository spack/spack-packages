# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class NvptxTools(AutotoolsPackage):
    """nvptx-tools: A collection of tools for use with nvptx-none GCC
    toolchains. These tools are necessary when building a version
    of GCC that enables offloading of OpenMP/OpenACC code to NVIDIA
    GPUs."""

    homepage = "https://github.com/SourceryTools/nvptx-tools"
    git = "https://github.com/SourceryTools/nvptx-tools"

    version("2026-10-17", commit="58ccfa5783d59315d49c60fd9b7f076611b4e6ae")
    version("2023-09-13", commit="c321f1a3573dd89a12e3291d690207685a34df6e")
    version("2021-05-21", commit="d0524fbdc86dfca068db5a21cc78ac255b335be5")
    version("2018-03-01", commit="5f6f343a302d620b0868edab376c00b15741e39e")

    depends_on("c", type="build")  # generated
    depends_on("cxx", type="build")  # generated

    depends_on("binutils")
    # Since 2026-02-24, nvptx-none-as dlopens libnvJitLink.so or libnvrtc.so to verify its
    # output, and the RPATH to cuda's lib64 lets it find them without LD_LIBRARY_PATH.
    depends_on("cuda")

    def configure_args(self):
        # Since 2022 nvptx-tools ship their own cuda.h, and configure has no CUDA options
        if self.spec.satisfies("@:2021-05-21"):
            cuda_dir = self.spec["cuda"].prefix
            return [
                f"--with-cuda-driver-include={cuda_dir.include}",
                f"--with-cuda-driver-lib={cuda_dir.lib64}",
            ]
        return []
