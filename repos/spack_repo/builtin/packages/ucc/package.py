# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)
import glob
import os
import re

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage
from spack_repo.builtin.build_systems.cuda import CudaPackage
from spack_repo.builtin.build_systems.hpcx import (
    detect_hpcx_dependencies,
    hpcx_dependencies,
    hpcx_root,
)
from spack_repo.builtin.build_systems.rocm import ROCmPackage
from spack_repo.builtin.packages.nvidia_sharp.package import NvidiaSharp
from spack_repo.builtin.packages.ucx.package import Ucx

from spack.package import *


@detect_hpcx_dependencies("ucc/bin")
class Ucc(AutotoolsPackage, CudaPackage, ROCmPackage):
    """UCC is a collective communication operations API and library that is
    flexible, complete, and feature-rich for current and emerging programming
    models and runtimes.

    ``spack external find`` currently detects only the UCC of an NVIDIA HPC-X installation
    (``<root>/ucc``, next to ``<root>/hpcx-init.sh``); other installations have to be added to
    packages.yaml by hand."""

    homepage = "https://openucx.github.io/ucc/"
    url = "https://github.com/openucx/ucc/archive/refs/tags/v1.2.0.tar.gz"

    maintainers("zzzoom")
    tags = ["hpcx"]

    executables = ["^ucc_info$"]

    version("1.9.0", sha256="88f9d6049f80b7215cc21e2c1be04bab8bf5cc8aac39fa42d1927995b0f8fb4a")
    version("1.8.0", sha256="1fc0b7c5d6e5592ae1efff13705ff5cee2e67eba67914c2c70039e6854310b67")
    version("1.7.0", sha256="b40df0db75b8505844547574a3a7dad16c9033d7e1ca099ea8508bc57a62b454")
    version("1.6.0", sha256="c77897cdaec2114234504fd9259d5143a6933a8ee51aad52fbc4ad1c9752114d")
    version("1.5.1", sha256="7921424e4b6b756133497ab6fdfb8d038eea33f337d4c2dbce13f59e04d16e5b")
    version("1.5.0", sha256="7ab61a3215616ee9a7a6f51e61cfaac9e7055a12b233aef8d4a7218d2cb3860f")
    version("1.4.4", sha256="e098e427c7b72b5434ae1e0da2258ab3bc271142c136b0bf4cf40ef9948b70d0")
    version("1.3.0", sha256="b56379abe5f1c125bfa83be305d78d81a64aa271b7b5fff0ac17b86725ff3acf")
    version("1.2.0", sha256="c1552797600835c0cf401b82dc89c4d27d5717f4fb805d41daca8e19f65e509d")

    variant("cuda", default=False, description="Enable CUDA TL")
    variant("nccl", default=False, description="Enable NCCL TL", when="+cuda")
    variant("rccl", default=False, description="Enable RCCL TL", when="+rocm")
    variant("sharp", default=False, description="Enable SHARP TL")

    # https://github.com/openucx/ucc/pull/847
    patch(
        "https://github.com/openucx/ucc/commit/9d716eb9c964ec7a7a23e9ec663f28265ff8a357.patch?full_index=1",
        sha256="f99d1ba6b94360375d2ea59b04de9cbf6bb3290458bc86ce13891ba90522f7e2",
        when="@1.2.0 +cuda",
    )

    depends_on("c", type="build")  # generated
    depends_on("cxx", type="build")  # generated

    depends_on("autoconf", type="build")
    depends_on("automake", type="build")
    depends_on("libtool", type="build")

    depends_on("ucx")

    depends_on("nccl", when="+nccl")
    depends_on("rccl", when="+rccl")
    depends_on("nvidia-sharp", when="+sharp")

    with when("+nccl"):
        for arch in CudaPackage.cuda_arch_values:
            depends_on(
                "nccl +cuda cuda_arch={0}".format(arch), when="+cuda cuda_arch={0}".format(arch)
            )

    @classmethod
    def determine_version(cls, exe):
        # Only the UCC of an HPC-X installation (<root>/ucc/bin/ucc_info) is detected for now
        if not hpcx_root(os.path.dirname(exe), "ucc/bin"):
            return None
        output = Executable(exe)("-v", output=str, error=str)
        match = re.search(r"UCC version[=:\s]+(\d\S*)", output)
        return match.group(1) if match else None

    @classmethod
    def hpcx_spec(cls, root, mpi_prefix=None):
        """Spec of the UCC of the NVIDIA HPC-X installation in ``root`` with its prefix
        ("ucc@1.10.0" in <root>/ucc), as a dependency of other externals, or None."""
        prefix = join_path(root, "ucc")
        exe = join_path(prefix, "bin", "ucc_info")
        version = cls.determine_version(exe) if os.path.isfile(exe) else None
        return Spec.from_detection(f"ucc@{version}", external_path=prefix) if version else None

    @classmethod
    def determine_variants(cls, exes, version):
        results = []
        for exe in exes:
            prefix = os.path.dirname(os.path.dirname(exe))
            # The GPU support is built as components that are loaded at run time
            components = join_path(prefix, "lib", "ucc")

            def built(name):
                return bool(glob.glob(join_path(components, f"libucc_{name}.so*")))

            variants = []
            cuda, rocm = built("mc_cuda"), built("mc_rocm")
            variants.append("+cuda" if cuda else "~cuda")
            if cuda:
                variants.append("+nccl" if built("tl_nccl") else "~nccl")
            variants.append("+rocm" if rocm else "~rocm")
            if rocm:
                variants.append("+rccl" if built("tl_rccl") else "~rccl")
            variants.append("+sharp" if built("tl_sharp") else "~sharp")
            results.append(" ".join(variants))
        return results

    @classmethod
    def hpcx_dependencies(cls, root, prefix, spec):
        # In an HPC-X installation, UCC is built against the UCX (and SHARP) next to it
        sharp = [NvidiaSharp] if spec.satisfies("+sharp") else []
        return hpcx_dependencies(root, Ucx, *sharp)

    def autoreconf(self, spec, prefix):
        Executable("./autogen.sh")()

    def configure_args(self):
        args = []
        args.extend(self.with_or_without("cuda", activation_value="prefix"))
        args.extend(self.with_or_without("nccl", activation_value="prefix"))
        if self.spec.satisfies("+sharp"):
            args.append(f"--with-sharp={self.spec['nvidia-sharp'].prefix}")
        else:
            args.append("--without-sharp")

        if "+cuda" in self.spec:
            if self.spec.variants["cuda_arch"].values != ("none",):
                gencode_args = self.cuda_flags(self.spec.variants["cuda_arch"].values)
                args.append(f"--with-nvcc-gencode={' '.join(gencode_args)}")

        if self.spec.satisfies("+rocm"):
            cppflags = " ".join(
                "-I" + include_dir
                for include_dir in (
                    self.spec["hip"].prefix.include,
                    self.spec["hip"].prefix.include.hip,
                    self.spec["hsa-rocr-dev"].prefix.include.hsa,
                )
            )
            ldflags = " ".join(
                "-L" + library_dir
                for library_dir in (
                    self.spec["hip"].prefix.lib,
                    self.spec["hsa-rocr-dev"].prefix.lib,
                )
            )
            args.extend(["CPPFLAGS=" + cppflags, "LDFLAGS=" + ldflags])
            args.append("--with-rocm=" + self.spec["hip"].prefix)
            args.append("--with-ucx=" + self.spec["ucx"].prefix)
            # Forward amdgpu_target as explicit --offload-arch flags. Without
            # this UCC defaults to --with-rocm-arch=all, which appends
            # --offload-arch=native (requires a GPU on the build host and
            # omits some archs).
            amdgpu_targets = self.spec.variants["amdgpu_target"].value
            if amdgpu_targets != ("none",):
                offload = " ".join("--offload-arch=" + t for t in amdgpu_targets)
                args.append("--with-rocm-arch=" + offload)
            args.extend(self.with_or_without("rccl", activation_value="prefix"))
        else:
            args.append("--without-rocm")
        return args
