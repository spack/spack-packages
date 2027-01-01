# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

import itertools
import re

from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack_repo.builtin.build_systems.rocm import ROCmLibrary, ROCmPackage
from spack_repo.builtin.packages.boost.package import Boost

from spack.package import *


class MiopenHip(ROCmLibrary, CMakePackage):
    """AMD's library for high performance machine learning primitives."""

    homepage = "https://github.com/ROCm/MIOpen"
    git = "https://github.com/ROCm/rocm-libraries.git"

    tags = ["rocm"]
    maintainers("srekolam", "renjithravindrankannath", "afzpatel")
    libraries = ["libMIOpen"]
    license("MIT")

    rocm_url_map = [
        ("7.1.1", "https://github.com/ROCm/MIOpen/archive/refs/tags/rocm-{0}.tar.gz"),
        ("7.2.3", "https://github.com/ROCm/rocm-libraries/archive/rocm-{0}.tar.gz"),
        (None, "https://github.com/ROCm/rocm-libraries/archive/refs/tags/therock-{1}.{2}.tar.gz"),
    ]
    version(
        "10.3.0", branch="release/therock-10.3", commit="b804a7cfe2da265e5185f066c5e700bc96345797"
    )
    version("10.2.0", sha256="60d38a107c19bc231e34586103e7ec5f194c1ca55eeb2091f0bda277802f6e6e")
    version("10.1.0", sha256="70e9a7e2118e44328fc2fb2d20f7d414cca6a8f7cbcefc0af245db1982129bf5")
    version("10.0.0", sha256="eb7f255d6627d3cfb312a7bcf41d701517ecaeac88382b56f2bde8d4947ea592")
    version("7.14.0", sha256="7bd30a64e1ac823861db07d9fe115256a16f02c527de49a6ecbdbbcb4018c0d8")
    version("7.13.0", sha256="ae19ac6c8a86d0e1685d937409390506fa0f80f3cb82ea3e3b76071898c25771")
    version("7.2.3", sha256="300cc50720d40bad7c7ed1f6d67e8c5ebecaba62c07a6ea1cc5813c0ea2e41b5")
    version("7.2.1", sha256="bc5140deec3b1c93c13796a8a6d2cb7e50aa87fd89f60f87c8d801d66f2fd156")
    version("7.2.0", sha256="8ad5f4a11f1ed8a7b927f2e65f24083ca6ce902a42021a66a815190a91ccb654")
    version("7.1.1", sha256="98c72a2b5ca541d6c172facdf0f15729207ab52ca9af36c00e2480c5b27c5b99")
    version("7.1.0", sha256="3fa0a7c8ef959ad889aac0109e6bf74de2a54f7e3ab057f98e2dc4fb65eb1599")
    version("7.0.2", sha256="f8e0fbc7e007d8b37b47a9369a9f849ab708d4fd8681a70c4f545d7ed1aa3ba0")
    version("7.0.0", sha256="f835c204deaf299ee9525b9a77be329d6f4f0cdf808a1c39bb3c461b12ff1b53")
    version("6.4.3", sha256="d78eacc4314da049cc3d39877ee5b6b64b463f900be4a84c0b0b6d7a6f56148d")
    version("6.4.2", sha256="30c475a07af5b955e40b4b5dca705d2ea5c2e51112d1b24c0216046f22f45bc1")
    version("6.4.1", sha256="3e9e8bc8d9dfb31b27e955ead3430825e88b7f1501d289ba023d34208916c724")
    version("6.4.0", sha256="5b101f9177d49654968a3f3c01c9eede561a8fe5178f2ae4d8e5acb16b0b17e6")
    version("6.3.3", sha256="755beaec2e97aa4fafcdb07e4becbcddcb0c3cef6af256a04716d46e90c2f520")
    version("6.3.2", sha256="7abda3b437e396a1611a6f63e73ab1656d45d5405194504136c0ccbb75b81fea")
    version("6.3.1", sha256="edb82a74086fb96f8d7ee9e50a180302f716332cd0dff96bf7244bdc6fab5895")
    version("6.3.0", sha256="171834978d6316a5ec7607d4b10c7c69e5bfe9064edae8bdb9b207e578b41c1d")
    version("6.2.4", sha256="8e4836e007e5e66fa487288887a098aaeeb95f3c63a19c2b91f6e848c023a040")
    version("6.2.1", sha256="c7abe5ae7a332813a3c3da849e9a50b91221fe05c6bb622413e5b048b1f15982")
    version("6.2.0", sha256="f4473f724362732019d505a0e01c17b060b542350859cb1e4bd4e3898b609276")
    version("6.1.2", sha256="c8ff4af72264b2049bfe2685d581ea0f3e43319db7bd00dc347159bcf2731614")
    version("6.1.1", sha256="cf568ea16dd23b32fe89e250bb33ed4722fea8aa7f407cc66ff37c37aab037ce")
    version("6.1.0", sha256="3b373117eaeaf618aab9b39bb22e9950fd49bd0e264c8587b0c51fa348afe0d1")
    version("6.0.2", sha256="e6f671bd6af59f7470f42cda2ff9e77441d8f6c2105772bbf855d31da1085ffa")
    version("6.0.0", sha256="a0718a48353be30ff98118ade511f0c1b454e394d8f934aefe7dd6946562b2e9")
    version("5.7.1", sha256="912a658fe21ce6f1982b0f2ff251c3f7bb618f2e7e9876d983bcb54e3cd7129e")
    version("5.7.0", sha256="5cd0b62254469e1c246d5890d2b78f8aedcf42cf8a327eabc1a391b83bcd14e1")

    amdgpu_targets = ROCmPackage.amdgpu_targets

    variant(
        "amdgpu_target",
        values=auto_or_any_combination_of(*amdgpu_targets),
        sticky=True,
        description="AMD GPU targets for composable-kernel when +ck",
    )
    variant(
        "ck",
        default=True,
        description="Enable MIOpen to use composable kernels for various operation",
    )
    variant("asan", default=False, description="Build with address-sanitizer enabled or disabled")
    variant("hipblaslt", default=True, when="@6.3:", description="Build with hipblaslt")

    conflicts("+asan", when="os=rhel9")
    conflicts("+asan", when="os=centos7")
    conflicts("+asan", when="os=centos8")

    depends_on("c", type="build")
    depends_on("cxx", type="build")

    depends_on("cmake@3.5:", type="build")
    depends_on("pkgconfig", type="build")

    # TODO: replace this with an explicit list of components of Boost,
    # for instance depends_on('boost +filesystem')
    # See https://github.com/spack/spack/pull/22303 for reference
    depends_on(Boost.with_default_variants)
    depends_on("boost@1.67.0:1.73.0", when="@:7.1")
    # requirements.txt has boost 1.83
    depends_on("boost@1.83:", when="@7.2:10.0")
    depends_on("bzip2")
    depends_on("sqlite")
    depends_on("half@1")
    depends_on("zlib-api")
    # Inside requirements.txt of the miopen repository, frugally-deep is
    # is using ROCm/frugally-deep@9683d557eb672ee2304f80f6682c51242d748a50
    # this is specfically mapped to frugally-deep@0.15.x using later 0.16
    # versions or above is causing an issue,
    # https://github.com/ROCm/MIOpen/issues/3588 and requires updates to
    # src/kernels/gfx9[08|0a|42].tn.model to support this
    # new format to support frugally-deep 0.16.0 or later

    depends_on("frugally-deep@0.15.31", when="@6.3:")

    patch("miopen-hip-include-nlohmann-include-directory.patch", when="@5.7")
    patch("0002-add-include-dir-miopen-hip-6.0.0.patch", when="@6.0")
    patch("0001-link-with-roctracer-when-building-miopendriver-6.1.0.patch", when="@6.1")
    patch("0001-link-with-roctracer-when-building-miopendriver-6.2.0.patch", when="@6.2")
    patch(
        "https://github.com/ROCm/MIOpen/commit/f60aa1ff89f8fb596b4a6a4c70aa7d557803db87.patch?full_index=1",
        sha256="843ebbe79c62c7d720776a6250db9f169463973fa22977e60998dfe5c44f1c45",
        when="@5.7",
    )
    patch(
        "https://github.com/ROCm/MIOpen/commit/d1a25ad0f4fc90dffea7a5dbb9cc7a9983a004c2.patch?full_index=1",
        sha256="3001a90202b572a5cd86a51905064903bcee74d8fa0d9649ee9732274c207801",
        when="@6.3:6.4",
    )

    for ver in ["5.7.0", "5.7.1", "6.0.0", "6.0.2", "6.1.0", "6.1.1", "6.1.2"]:
        depends_on(f"rocm-cmake@{ver}:", type="build", when=f"@{ver}")
        depends_on(f"hip@{ver}", when=f"@{ver}")
        depends_on(f"rocm-clang-ocl@{ver}", when=f"@{ver}")
        depends_on(f"composable-kernel@{ver}", when=f"@{ver} +ck")
        depends_on(f"rocblas@{ver}", when=f"@{ver}")
    for tgt in itertools.chain(["auto"], amdgpu_targets):
        depends_on(
            f"composable-kernel amdgpu_target={tgt}", when=f"@:6.1.2 +ck amdgpu_target={tgt}"
        )
        depends_on(f"rocblas amdgpu_target={tgt}", when=f"@:6.1.2 amdgpu_target={tgt}")

    for ver in ["6.0.0", "6.0.2", "6.1.0", "6.1.1", "6.1.2"]:
        depends_on(f"roctracer-dev@{ver}", when=f"@{ver}")

    for ver in [
        "6.2.0",
        "6.2.1",
        "6.2.4",
        "6.3.0",
        "6.3.1",
        "6.3.2",
        "6.3.3",
        "6.4.0",
        "6.4.1",
        "6.4.2",
        "6.4.3",
        "7.0.0",
        "7.0.2",
        "7.1.0",
        "7.1.1",
        "7.2.0",
        "7.2.1",
        "7.2.3",
        "7.13.0",
        "7.14.0",
        "10.0.0",
        "10.1.0",
        "10.2.0",
        "10.3.0",
    ]:
        depends_on(f"rocm-cmake@{ver}:", type="build", when=f"@{ver}")
        depends_on(f"roctracer-dev@{ver}", when=f"@{ver}")
        depends_on(f"hip@{ver}", when=f"@{ver}")
        depends_on(f"rocblas@{ver}", when=f"@{ver}")
        depends_on(f"rocrand@{ver}", when=f"@{ver}")
        depends_on(f"composable-kernel@{ver}", when=f"@{ver} +ck")
        depends_on(f"llvm-amdgpu@{ver}", when=f"@{ver}")
    for tgt in itertools.chain(["auto"], amdgpu_targets):
        depends_on(f"rocblas amdgpu_target={tgt}", when=f"@6.2.0: amdgpu_target={tgt}")
        depends_on(f"rocrand amdgpu_target={tgt}", when=f"@6.2.0: amdgpu_target={tgt}")
        depends_on(
            f"composable-kernel amdgpu_target={tgt}", when=f"@6.2.0: +ck amdgpu_target={tgt}"
        )

    for ver in [
        "6.3.0",
        "6.3.1",
        "6.3.2",
        "6.3.3",
        "6.4.0",
        "6.4.1",
        "6.4.2",
        "6.4.3",
        "7.0.0",
        "7.0.2",
        "7.1.0",
        "7.1.1",
        "7.2.0",
        "7.2.1",
        "7.2.3",
        "7.13.0",
        "7.14.0",
        "10.0.0",
        "10.1.0",
        "10.2.0",
        "10.3.0",
    ]:
        depends_on(f"hipblas@{ver}", when=f"@{ver}")
        depends_on(f"hipblaslt@{ver}", when=f"@{ver} +hipblaslt")
    for tgt in itertools.chain(["auto"], amdgpu_targets):
        depends_on(f"hipblas amdgpu_target={tgt}", when=f"@6.3.0: amdgpu_target={tgt}")
        depends_on(
            f"hipblaslt amdgpu_target={tgt}", when=f"@6.3.0: +hipblaslt amdgpu_target={tgt}"
        )
    for ver in [
        "6.3.0",
        "6.3.1",
        "6.3.2",
        "6.3.3",
        "6.4.0",
        "6.4.1",
        "6.4.2",
        "6.4.3",
        "7.0.0",
        "7.0.2",
        "7.1.0",
        "7.1.1",
        "7.2.0",
        "7.2.1",
        "7.2.3",
    ]:
        depends_on(f"rocmlir@{ver}", when=f"@{ver}")

    depends_on("nlohmann-json", type="link")
    depends_on("googletest", when="@6.1:")

    @property
    def root_cmakelists_dir(self):
        if self.spec.satisfies("@7.2:"):
            return "projects/miopen"
        else:
            return "."

    def setup_build_environment(self, env: EnvironmentModifications) -> None:
        lib_dir = self.spec["zlib-api"].libs.directories[0]
        env.prepend_path("LIBRARY_PATH", lib_dir)
        if self.spec.satisfies("+asan"):
            env.set("CC", f"{self.spec['llvm-amdgpu'].prefix}/bin/clang")
            env.set("CXX", f"{self.spec['llvm-amdgpu'].prefix}/bin/clang++")
            env.set("ASAN_OPTIONS", "detect_leaks=0")
            env.set("CFLAGS", "-fsanitize=address -shared-libasan")
            env.set("CXXFLAGS", "-fsanitize=address -shared-libasan")
            env.set("LDFLAGS", "-fuse-ld=lld")
        if self.spec.satisfies("%gcc@8.0:8.9") and self.spec.satisfies("@6.1:"):
            env.append_flags("LDFLAGS", "-lstdc++fs")

    def get_bitcode_dir(self):
        return self.spec["llvm-amdgpu"].prefix.amdgcn.bitcode

    @classmethod
    def determine_version(cls, lib):
        match = re.search(r"lib\S*\.so\.\d+\.\d+\.(\d)(\d\d)(\d\d)", lib)
        if match:
            ver = "{0}.{1}.{2}".format(
                int(match.group(1)), int(match.group(2)), int(match.group(3))
            )
        else:
            ver = super().determine_version(lib)
        return ver

    def cmake_args(self):
        spec = self.spec

        args = [
            self.define("MIOPEN_BACKEND", "HIP"),
            self.define(
                "CMAKE_CXX_COMPILER", "{0}/bin/clang++".format(spec["llvm-amdgpu"].prefix)
            ),
            self.define(
                "MIOPEN_AMDGCN_ASSEMBLER", "{0}/bin/clang".format(spec["llvm-amdgpu"].prefix)
            ),
            self.define("Boost_USE_STATIC_LIBS", "Off"),
            self.define("HIP_PREFIX_PATH", spec["hip"].prefix),
            self.define("DEVICELIBS_PREFIX_PATH", self.get_bitcode_dir()),
            self.define_from_variant("MIOPEN_USE_COMPOSABLEKERNEL", "ck"),
        ]
        if self.spec.satisfies("@:6.1"):
            args.append(
                "-DNLOHMANN_JSON_INCLUDE={0}".format(self.spec["nlohmann-json"].prefix.include)
            )
        if self.spec.satisfies("@:6.2"):
            args.append(self.define("MIOPEN_ENABLE_AI_KERNEL_TUNING", "OFF"))
            args.append(self.define("MIOPEN_USE_MLIR", "OFF"))
            args.append(self.define("MIOPEN_ENABLE_AI_IMMED_MODE_FALLBACK", "OFF"))
        if self.spec.satisfies("@6.0:6.2"):
            args.append(
                "-DROCTRACER_INCLUDE_DIR={0}".format(self.spec["roctracer-dev"].prefix.include)
            )
            args.append("-DROCTRACER_LIB_DIR={0}".format(self.spec["roctracer-dev"].prefix.lib))
            args.append("-DSQLITE_INCLUDE_DIR={0}".format(self.spec["sqlite"].prefix.include))
        if self.spec.satisfies("@6.1:6.2"):
            args.append(self.define("MIOPEN_USE_ROCTRACER", "ON"))
            args.append(
                self.define(
                    "CMAKE_CXX_FLAGS",
                    f"-I{self.spec['nlohmann-json'].prefix.include} "
                    f"-I{self.spec['sqlite'].prefix.include} ",
                )
            )
        if self.spec.satisfies("@6.3:"):
            args.append(self.define_from_variant("MIOPEN_USE_HIPBLASLT", "hipblaslt"))
        if self.spec.satisfies("@7:"):
            args.append(
                self.define(
                    "MIOPEN_OFFLOADBUNDLER_BIN",
                    f"{self.spec['llvm-amdgpu'].prefix.bin}/clang-offload-bundler",
                )
            )
        if self.spec.satisfies("@7.13:"):
            args.append(self.define("MIOPEN_USE_MLIR", "OFF"))
        if self.spec.satisfies("@7.2:") and "auto" not in self.spec.variants["amdgpu_target"]:
            args.append(self.define_from_variant("GPU_TARGETS", "amdgpu_target"))
        return args
