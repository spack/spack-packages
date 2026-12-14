# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

import platform

from spack_repo.builtin.build_systems.cuda import CudaPackage
from spack_repo.builtin.build_systems.generic import Package

from spack.package import *

_versions = {
    "0.9.1.3056": {
        "Linux-x86_64": dict(
            sha256="35fea4df2bb08a496981f34c0d486f0753d3766a31d60dbe6daa6f16673cd1cc",
            url="https://developer.download.nvidia.com/compute/cublasmp/redist/libcublasmp/linux-x86_64/libcublasmp-linux-x86_64-0.9.1.3056_cuda12-archive.tar.xz",
        ),
        "Linux-aarch64": dict(
            sha256="51aed588b7faf5c96c283010792c7fa703311037867ef9a5f99af5f3e04e4623",
            url="https://developer.download.nvidia.com/compute/cublasmp/redist/libcublasmp/linux-sbsa/libcublasmp-linux-sbsa-0.9.1.3056_cuda12-archive.tar.xz",
        ),
    },
    "0.5.0.898": {
        "Linux-x86_64": dict(
            sha256="e8bc831d743bbbf5f5af8b728ab4da74acdcea37c4ee1022e63f8f537d5488a2",
            url="https://developer.download.nvidia.com/compute/cublasmp/redist/libcublasmp/linux-x86_64/libcublasmp-linux-x86_64-0.5.0.898_cuda12-archive.tar.xz",
        ),
        "Linux-aarch64": dict(
            sha256="6e548a11bd6ba6c4aef77c9d1c16bdc39b7ec268547f856c5dab39085fbb7fd4",
            url="https://developer.download.nvidia.com/compute/cublasmp/redist/libcublasmp/linux-sbsa/libcublasmp-linux-sbsa-0.5.0.898_cuda12-archive.tar.xz",
        ),
    },
}


class Cublasmp(Package, CudaPackage):
    """
    NVIDIA cuBLASMp is a high-performance, multi-process, GPU-accelerated library
    for distributed basic dense linear algebra.
    """

    homepage = "https://docs.nvidia.com/cuda/cublasmp/"
    url = "https://developer.download.nvidia.com/compute/cublasmp/redist/libcublasmp/"

    maintainers("albestro")

    # NVIDIA supplies these archives only for Linux.
    skip_version_audit = ["platform=darwin", "platform=windows"]

    license("UNKNOWN")

    for ver, packages in _versions.items():
        package = packages.get(f"{platform.system()}-{platform.machine()}")
        if package:
            version(ver, **package)

    conflicts("~cuda", msg="cuBLASMp requires CUDA")

    depends_on("cuda@12:")
    # The new redistributables use CUDA 12 and NCCL Symmetric Memory.
    depends_on("cuda@12", when="@0.9.1:")
    depends_on("nvshmem@3.1:", when="@:0.7")
    depends_on("nccl@2.18.5:")
    depends_on("nccl@2.29.2:", when="@0.9.1:")
    depends_on("patchelf", type="build", when="@0.9.1:")

    # Spack writes compute capability 6.0 as "60", for example.
    # The new CUDA 12 binaries require compute capability 7.0 or newer.
    for cuda_arch in (
        "10",
        "11",
        "12",
        "13",
        "20",
        "21",
        "30",
        "32",
        "35",
        "37",
        "50",
        "52",
        "53",
        "60",
        "61",
        "62",
    ):
        conflicts(
            f"cuda_arch={cuda_arch}", when="@0.9.1:", msg="cuBLASMp 0.9.1 requires SM 70 or newer"
        )

    for cuda_arch in CudaPackage.cuda_arch_values:
        with when(f"cuda_arch={cuda_arch}"):
            depends_on(f"nvshmem cuda_arch={cuda_arch}", when="@:0.7")
            depends_on(f"nccl cuda_arch={cuda_arch}")

    def install(self, spec, prefix):
        install_tree(".", prefix)
        if spec.satisfies("@0.9.1:"):
            # Resolve CUDA and NCCL from their separate Spack prefixes.
            rpaths = ["$ORIGIN"]
            for dependency in ("cuda", "nccl"):
                rpaths.extend(spec[dependency].libs.directories)
            patchelf = Executable(spec["patchelf"].prefix.bin.patchelf)
            patchelf("--set-rpath", ":".join(rpaths), join_path(prefix.lib, "libcublasmp.so"))
