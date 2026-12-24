# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

import os
from glob import glob

from spack_repo.builtin.build_systems import cmake, makefile
from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack_repo.builtin.build_systems.makefile import MakefilePackage

from spack.package import *


class Libxsmm(CMakePackage, MakefilePackage):
    """Library for specialized dense
    and sparse matrix operations,
    and deep learning primitives."""

    homepage = "https://github.com/libxsmm/libxsmm"
    url = "https://github.com/libxsmm/libxsmm/archive/2.0.0.tar.gz"
    git = "https://github.com/libxsmm/libxsmm.git"

    maintainers("hfp")

    license("BSD-3-Clause")

    build_system("makefile", conditional("cmake", when="@2:"), default="makefile")

    # Pre-2.0 snapshot retained for one deprecation cycle.
    version(
        "main-2023-11",
        commit="0d9be905527ba575c14ca5d3b4c9673916c868b2",
        deprecated=True,
    )
    version("main", branch="main")
    version("2.1.1", sha256="fa9d49af45d22c922b62d90476d7037b73cf5961046e743f246e0b10ec781b36")
    version("2.1.0", sha256="704ed8f99b61a767798ed1ee1cadc5d185ca449f466a2bae37930f68c65961e9")
    version("2.0.0", sha256="7e532dc5520f864ce6d7f44f3fd50365e3edb23da97dbdc54fd53845d86a290b")
    version(
        "1.17-cp2k",
        commit="e0c4a2389afba36c453233ad7de07bd92c715bec",
        deprecated=True,
    )
    version("1.17", sha256="8b642127880e92e8a75400125307724635ecdf4020ca4481e5efe7640451bb92")
    version("1.16.3", sha256="e491ccadebc5cdcd1fc08b5b4509a0aba4e2c096f53d7880062a66b82a0baf84")
    version("1.16.2", sha256="bdc7554b56b9e0a380fc9c7b4f4394b41be863344858bc633bc9c25835c4c64e")
    version("1.16.1", sha256="93dc7a3ec40401988729ddb2c6ea2294911261f7e6cd979cf061b5c3691d729d")
    version("1.16", sha256="4f4f2ad97815413af80821d2e306eb6f00541941ad412662da05c02361a20e07")
    version("1.15", sha256="499e5adfbf90cd3673309243c2b56b237d54f86db2437e1ac06c8746b55ab91c")
    version("1.14", sha256="9c0af4509ea341d1ee2c6c19fc6f19289318c3bd4b17844efeb9e7f9691abf76")
    version("1.13", sha256="47c034e169820a9633770eece0e0fdd8d4a744e09b81da2af8c2608a4625811e")
    version("1.12.1", sha256="3687fb98da00ba92cd50b5f0d18b39912c7886dad3856843573aee0cb34e9791")
    version("1.12", sha256="37432fae4404ca12d8c5a205bfec7f9326c2d607d9ec37680f42dae60b52382a")
    version("1.11", sha256="5fc1972471cd8e2b8b64ea017590193739fc88d9818e3d086621e5c08e86ea35")
    version("1.10", sha256="2904f7983719fd5c5af081121c1d028d45b10b854aec9a9e67996a0602631abc")
    version("1.9", sha256="cd8532021352b4a0290d209f7f9bfd7c2411e08286a893af3577a43457287bfa")
    version("1.8.3", sha256="08ed4a67731d07c739fa83c426a06a5a8fe576bc273da4bab84eb0d1f4405011")
    version("1.8.2", sha256="252ab73e437f5fcc87268df1ac130ffe6eb41e4281d9d3a3eaa7d591a85a612f")
    version("1.8.1", sha256="2ade869c3f42f23b5263c7d594aa3c7e5e61ac6a3afcaf5d6e42899d2a7986ce")
    version("1.8", sha256="0330201afb5525d0950ec861fec9dd75eb40a03845ebe03d2c635cf8bfc14fea")
    version("1.7.1", sha256="9d3f63ce3eed62f04e4036de6f2be2ce0ff07781ca571af6e0bf85b077edf17a")
    version("1.7", sha256="2eea65624a697e74b939511cd2a686b4c957e90c99be168fe134d96771e811ad")
    version("1.6.6", sha256="7c048a48e17f7f14a475be7b83e6e941289e03debb42ce9e02a06353412f9f2a")
    version("1.6.5", sha256="5231419a8e13e7a6d286cf25d32a3aa75c443a625e5ea57024d36468bc3d5936")
    version("1.6.4", sha256="3788bf1cdb60f119f8a04ed7ed96861322e539ce2d2ea977f00431d6b2b80beb")
    version("1.6.3", sha256="afad4f75ec5959bc3b18b741f3f16864f699c8b763598d01faf6af029dded48c")
    version("1.6.2", sha256="c1ad21dee1239c9c2422b2dd2dc83e7a364909fc82ff9bd6ce7d9c73ee4569de")
    version("1.6.1", sha256="1dd81077b186300122dc8a8f1872c21fd2bd9b88286ab9f068cc7b62fa7593a7")
    version("1.6", sha256="c2a56f8cdc2ab03a6477ef98dbaa00917674fda59caa2824a1a29f78d2255ba5")
    version("1.5.2", sha256="a037b7335932921960d687ef3d49b50ee38a83e0c8ad237bc20d3f4a0523f7d3")
    version("1.5.1", sha256="9e2a400e63b6fb2d4954e53536090eb8eb6f0ca25d0f34dd3a4f166802aa3d54")
    version("1.5", sha256="c52568c5e0e8dc9d8fcf869a716d73598e52f71c3d83af5a4c0b3be81403b423")
    version("1.4.4", sha256="bf4a0fff05cf721e11cb6cdb74f3d27dd0fa67ccc024055f2d9dd5dbd928c7c0")
    version("1.4.3", sha256="5033c33038ba4a75c675387aeb7c86b629e43ffc0a40df0b78e4ed52e4b5bd90")
    version("1.4.2", sha256="9c89391635be96759486a245365793bc4593859e6d7957b37c39a29f9b4f95eb")
    version("1.4.1", sha256="c19be118694c9b4e9a61ef4205b1e1a7e0c400c07f9bce65ae430d2dc2be5fe1")
    version("1.4", sha256="cf483a370d802bd8800c06a12d14d2b4406a745c8a0b2c8722ccc992d0cd72dd")

    variant("shared", default=False, description="Build shared libraries")

    # These switches are implemented by the GNU Make build only. Do not
    # expose them for CMake, where they would otherwise be silently ignored.
    with when("build_system=makefile"):
        variant(
            "debug", default=False, description="With call-trace (LIBXSMM_TRACE); unoptimized."
        )
        variant(
            "header-only",
            default=False,
            when="@1.6.2:",
            description="With header-only installation",
        )
        variant("generator", default=False, description="With generator executable(s)")
        variant(
            "blas",
            default="default",
            multi=False,
            description="Control behavior of BLAS calls",
            values=("default", "0", "1", "2"),
        )
        variant(
            "large_jit_buffer",
            default=False,
            when="@1.17:",
            description="Max. JIT buffer size increased to 256 KiB",
        )
        variant(
            "wrap",
            default="0",
            when="@1.17-cp2k",
            description="Control interception of BLAS GEMM calls",
        )

    depends_on("c", type="build")  # generated
    depends_on("cxx", type="build")  # generated
    depends_on("fortran", type="build")  # generated

    depends_on("python", type="build")

    depends_on("cmake@3.13:", type="build", when="build_system=cmake")

    with when("build_system=makefile"):
        # A recent `as` is needed to compile libxsmm until version 1.17
        # (<https://github.com/spack/spack/issues/28404>), but not afterwards
        # (<https://github.com/spack/spack/pull/21671#issuecomment-779882282>).
        # On macOS binutils+gas+ld is unbuildable (recipe fails against the
        # current SDK) and unavailable from Homebrew (no gas/ld), so an
        # unconditional dep breaks builds that do not need it.
        depends_on("binutils+ld+gas@2.33:", type="build", when="@:1.16")

    # Although it predates CMake support, this snapshot starts with the
    # infinity-version component "main" and therefore satisfies "@2:".
    conflicts("build_system=cmake", when="@main-2023-11")

    # Version 2.0 supports both x86_64 and aarch64
    requires("target=x86_64:", "target=aarch64:")
    requires("target=x86_64:", when="@:1")

    @property
    def libs(self):
        result = find_libraries(["libxsmm", "libxsmmf"], root=self.prefix, recursive=True)
        if len(result) == 0:
            result = find_libraries(
                ["libxsmm", "libxsmmf"], root=self.prefix, shared=False, recursive=True
            )
        return result


class CMakeBuilder(cmake.CMakeBuilder):
    def cmake_args(self):
        return [self.define_from_variant("BUILD_SHARED_LIBS", "shared")]


class MakefileBuilder(makefile.MakefileBuilder):
    def _make_args(self, spec, prefix):
        make_args = [
            f"CC={spack_cc}",
            f"CXX={spack_cxx}",
            f"FC={spack_fc}",
            f"PREFIX={prefix}",
        ]
        if spec.satisfies("@1.17-cp2k"):
            make_args += [f"WRAP={spec.variants['wrap'].value}"]

        # JIT (AVX and later) makes MNK, M, N, or K spec. superfluous
        # make_args += ['MNK=1 4 5 6 8 9 13 16 17 22 23 24 26 32']

        # include call trace as the build is already de-optimized
        if spec.satisfies("+debug"):
            make_args += ["DBG=1"]
            make_args += ["TRACE=1"]

        blas_val = spec.variants["blas"].value
        if blas_val != "default":
            make_args += [f"BLAS={blas_val}"]

        if spec.satisfies("+large_jit_buffer"):
            make_args += ["CODE_BUF_MAXSIZE=262144"]

        return make_args

    def build(self, pkg, spec, prefix):
        # include symbols by default
        make_args = self._make_args(spec, prefix)

        if spec.satisfies("+shared"):
            make(*(make_args + ["STATIC=0"]))

        # STATIC=1 must be explicit: without it, libxsmm 2.x builds both static and shared
        # libraries (BUILD=2), so ~shared would still install shared libraries.
        make(*(make_args + ["STATIC=1"]))

    def install(self, pkg, spec, prefix):
        # The 2.x install target relocates installed libraries on macOS and
        # Linux. The main-2023 snapshot predates this despite satisfying @2:.
        if spec.satisfies("@2:") and not spec.satisfies("@main-2023-11"):
            make_args = self._make_args(spec, prefix)
            make_args += ["STATIC=0" if spec.satisfies("+shared") else "STATIC=1"]
            make("install", *make_args)
            return

        install_tree("include", prefix.include)

        # move pkg-config files to their right place
        mkdirp("lib/pkgconfig")
        for pcfile in glob("lib/*.pc"):
            os.rename(pcfile, os.path.join("lib/pkgconfig", os.path.basename(pcfile)))

        # always install libraries
        install_tree("lib", prefix.lib)

        # The 1.x releases and main-2023 snapshot predate the relocation in
        # the upstream install target.
        if spec.satisfies("platform=darwin +shared"):
            fix_darwin_install_name(prefix.lib)

        if spec.satisfies("+header-only"):
            install_tree("src", prefix.src)

        if spec.satisfies("+generator"):
            install_tree("bin", prefix.bin)

        mkdirp(prefix.doc)
        install(join_path("documentation", "*.md"), prefix.doc)
        install(join_path("documentation", "*.pdf"), prefix.doc)
        if spec.satisfies("@1.8.2:"):
            install("LICENSE.md", prefix.doc)
        else:
            install("README.md", prefix.doc)
            install("LICENSE", prefix.doc)
        if os.path.exists("version.txt"):
            install("version.txt", prefix.doc)
        else:
            install("VERSION", prefix.doc)
