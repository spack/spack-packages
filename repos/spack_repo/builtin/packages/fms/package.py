# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Fms(CMakePackage):
    """GFDL's Flexible Modeling System (FMS) is a software environment
    that supports the efficient development, construction, execution,
    and scientific interpretation of atmospheric, oceanic, and climate
    system models."""

    homepage = "https://github.com/NOAA-GFDL/FMS"
    url = "https://github.com/NOAA-GFDL/FMS/archive/refs/tags/2022.04.tar.gz"
    git = "https://github.com/NOAA-GFDL/FMS.git"

    license("LGPL-3.0-or-later")

    maintainers("AlexanderRichert-NOAA", "Hang-Lei-NOAA", "edwardhartnett", "rem1776", "climbfuji")
    version("2026.03", sha256="ce9d2b466c378f0d158b206151d7c2a345fea79aba075210e38c69728e0d9f6e")
    version("2026.02", sha256="65db44c961089c5e004dd8774cc4cfee75373c4684590d1146c8ff971f8480b7")
    version(
        "2026.01.01", sha256="1c8eb6d8b189342d335f785470f82b672105c85e7e3af58aaf1faf0b554d7035"
    )
    version("2026.01", sha256="aa481afbd4df3d09e42114a74ec5dc21bb85644335fbea378f48d0c1f22866d0")
    version("2025.04", sha256="d9d91a8594c65d9d51928a9f4f4ec6ffaaa0d1d00a752ca32f2ea1f91a70d3f0")
    version("2025.03", sha256="17bdbac86bd3b1e5c1c3a5496c1495e8badcd5f671c659b17921532c990f014c")
    version(
        "2025.02.01", sha256="a481a0d49cf4ca06476849600c2da41fb25053e930a8fabe2add09c3d2fbee9c"
    )
    version("2025.02", sha256="c9bbe4dd292520bc7454db25a72ce6a8ca56201be567a7dc461601e01bbd46c5")
    version(
        "2025.01.02", sha256="d1f3bdda08eb3620c1ea4fec46a744bce27b852021974f2d8b5d724f4fc3e80b"
    )
    version(
        "2025.01.01", sha256="aff4f0795484e47f036233d9044a4f7cc873b837f3585527ad17292a71cdb7bd"
    )
    version(
        "2024.01.02", sha256="e984a5c856547d9b49fab4f5ac76985f2b4f6d3ac0d29b76b34e827433767705"
    )
    version("2025.01", sha256="19997ef5468a06c60c1e7af3a56ab7f8a33da814a30827293ca34df5bd888d6f")
    version("2024.03", sha256="4c1e6bdfafcfec19a4a1c08770c313ab3135d47ec8319f6b07f24d2589caf44d")
    version("2024.02", sha256="47e5740bb066f5eb032e1de163eb762c7258880a2932f4cc4e34e769e0cc2b0e")
    version(
        "2024.01.01", sha256="41c8686bad2b1aed76275e35cbe1af855f7dfce9b6d8907744ea2e8174758f6a"
    )
    version("2024.01", sha256="29ac23a5a2a4765ae66d218bb261cb04f7ad44618205ab0924c4e66c9ef8fa38")
    version("2023.04", sha256="feb895ea2b3269ca66df296199a36af335f0dc281e2dab2f1bfebb19fd9c22c4")
    version("2023.03", sha256="008a9ff394efe6a8adbcf37dd45ca103e00ae25748fc2960b7bc54f2f3b08d85")
    version(
        "2023.02.01", sha256="1597f7a485d02e401ce76444b2401060d74bd032cbb060cef917f001b4ff14bc"
    )
    version("2023.02", sha256="dc029ffadfd82c334f104268bedd8635c77976485f202f0966ae4cf06d2374be")
    version(
        "2023.01.01", sha256="f83e2814a1e3ba439ab847ec8bb251f3889d5ca14fb20849507590adbbe8e899"
    )
    version("2023.01", sha256="6079ea885e9365513b453c77aadfc7c305bf413b840656bb333db1eabba0f18e")
    version("2022.04", sha256="f741479128afc2b93ca8291a4c5bcdb024a8cbeda1a26bf77a236c0f629e1b03")
    version("2022.03", sha256="42d2ac53d3c889a8177a6d7a132583364c0f6e5d5cbde0d980443b6797ad4838")
    version("2022.02", sha256="ad4978302b219e11b883b2f52519e1ee455137ad947474abb316c8654f72c874")
    version("2022.01", sha256="a1cba1f536923f5953c28729a28e5431e127b45d6bc2c15d230939f0c02daa9b")
    version("2021.04", sha256="dcb4fe80cb3b7846f7cf89b812afff09a78a10261ea048a851f28935d6b241b1")
    version(
        "2021.03.01", sha256="1f70e2a57f0d01e80fceb9ca9ce9661f5c1565d0437ab67618c2c4dfea0da6e9"
    )
    version("2021.03", sha256="a9fb6e85f44ff79e6f9e61e65f42a5ffd38fa661fe1a3e4da6f85ffacd2697ac")
    version(
        "2021.02.01", sha256="9b11d9474d7c90464af66d81fb86c4798cfa309b9a0da20b0fccf33c4f65386b"
    )
    version("2021.02", sha256="db810b2452a6952239f064b52c0c5c58fc62126057982111b9fcd64f1b3bd879")
    version("2021.01", sha256="38c748e2edb94ffeb021095d8bde4d74b7834610ce0ef1dbb4dce353eeb5cd96")
    version(
        "2020.04.02", sha256="bd6ce752b1018d4418398f14b9fc486f217de76bcbaaf2cdbf4c43e0b3f39f69"
    )
    version(
        "2020.04.01", sha256="2c409242de7dea0cf29f8dbf7495698b6bcac1eeb5c4599a728bdea172ffe37c"
    )

    # disable building unit tests during a normal build
    patch(
        "cmake-build-tests-option-2025.04.patch",
        sha256="4c02a3a19849002f5d47f72500e4b2f68ca8510acd4c9e3c09c9f5391525a4a2",
        when="@2025.04",
    )
    patch(
        "cmake-build-tests-option-2026.01.patch",
        sha256="eb043f992942224e3f8fc8dae22f4e53294ecadad83dd80a031c3d4465b7e4b8",
        when="@=2026.01",
    )
    patch(
        "cmake-build-tests-option-2026.01.01.patch",
        sha256="948342aceb3befcbbe5d4edc755a0d34ea5a7181052ac46b40f5429dcfbc09e6",
        when="@=2026.01.01",
    )

    # https://github.com/NOAA-GFDL/FMS/issues/1417
    patch(
        "https://github.com/NOAA-GFDL/FMS/commit/c9bba516ba1115d4a7660fba92f9d67cf3fd32ad.patch?full_index=1",
        sha256="07d5b68838bba61ee547bd4cd7c12d81228c91a80a966b8693694fa236d0ac30",
        when="@2023.03",
    )

    variant(
        "portable_kinds",
        description="Use iso_c_binding variable kinds",
        when="@2025.01:",
        default=False,
    )

    variant("shared", description="Build shared libraries", when="@2024.02:", default=False)
    # To build a shared/dynamic library, both `pic` and `shared` are required:
    requires("+pic", when="+shared", msg="The +shared variant requires +pic")
    # What the following patch is providing is available in version 2024.03
    # and newer so it is only needed to 2024.02
    patch(
        "https://github.com/NOAA-GFDL/fms/commit/361352e0b410373ba259259627f4b714b15cff57.patch?full_index=1",
        sha256="6c085485919d493c350d1692ea0b6b403fca1246c0c4bde3b50b44a08d887694",
        when="@2024.02",
    )
    # mixed precision and 64 bit real option are basically the same, only difference is in
    # the built library name
    variant(
        "precision",
        values=any_combination_of("32", "64", "mixed").with_default("mixed"),
        description=(
            "Specifies the default real size used during compilation. FMS supports mixed"
            + " precision (32 and 64 kind reals) in most interfaces regardless of the"
            + " option used"
        ),
        when="@2025.04:",
    )
    variant(
        "precision",
        values=("32", "64"),
        description="Build a version of the library with default 32 or 64 bit reals or both",
        default="32",
        multi=True,
        when="@:2025.03",
    )
    conflicts(
        "precision=32,64",
        when="@:2022.03",
        msg="FMS versions prior to 2022.04 do not support both 32 and 64 bit precision",
    )

    variant("gfs_phys", default=True, description="Use GFS Physics")
    variant("openmp", default=True, description="Use OpenMP")
    variant("quad_precision", default=True, description="quad precision reals")
    variant(
        "yaml",
        default=False,
        description="yaml input file support(requires libyaml)",
        when="@2021.04:",
    )

    # fms CMake omits a needed target_link_libraries statement, so the yaml symbols
    # never get linked into the exported fms target, causing downstream consumers to
    # fail with "undefined reference to yaml_*" at link time. Fixed upstream in
    # 2026.01 (github.com/noaa-gfdl/FMS commit d814ff6a, PR #1822); not backported to
    # any earlier release. This patch covers a recent part of the range.
    patch("fms-link-libyaml.patch", when="+yaml @2025.02:2025.04")

    variant(
        "constants",
        default="GFDL",
        description="Build with <X> constants parameter definitions",
        values=("GFDL", "GEOS", "GFS"),
        multi=False,
        when="@2022.02:",
    )
    variant(
        "pic", default=False, description="Build with position independent code", when="@2022.02:"
    )
    variant(
        "deprecated_io",
        default=False,
        description="Compiles with support for deprecated io modules fms_io and mpp_io",
        when="@2023.02:2025.02",
    )
    variant("large_file", default=False, description="Enable compiler definition -Duse_LARGEFILE.")
    variant(
        "internal_file_nml",
        default=True,
        description="Enable compiler definition -DINTERNAL_FILE_NML.",
        when="@:2026.01",
    )

    depends_on("c", type="build")  # generated
    depends_on("fortran", type="build")  # generated

    depends_on("cmake@3.22:", type="build", when="@2026.02:")

    depends_on("netcdf-c")
    depends_on("netcdf-fortran")
    depends_on("mpi")
    depends_on("libyaml", when="+yaml")
    depends_on("llvm-openmp", when="+openmp %apple-clang", type=("build", "run"))

    conflicts(
        "%fortran=oneapi@2025.1",
        when="@2025.04:",
        msg="FMS does not build with oneAPI 2025.1 (internal compiler error)",
    )
    conflicts(
        "%fortran=gcc@14.1.0",
        when="@2024.01.01:",
        msg="FMS does not support GCC 14.1.0 (compiler bug with strings)",
    )

    def cmake_args(self):
        args = [
            self.define_from_variant("GFS_PHYS"),
            self.define_from_variant("OPENMP"),
            self.define_from_variant("ENABLE_QUAD_PRECISION", "quad_precision"),
            self.define_from_variant("SHARED_LIBS", "shared"),
            self.define_from_variant("PORTABLE_KINDS", "portable_kinds"),
            self.define_from_variant("WITH_YAML", "yaml"),
            self.define_from_variant("CONSTANTS"),
            self.define_from_variant("LARGEFILE", "large_file"),
            self.define_from_variant("INTERNAL_FILE_NML"),
            self.define("32BIT", "precision=32" in self.spec),
            self.define("64BIT", "precision=64" in self.spec),
            self.define_from_variant("FPIC", "pic"),
            self.define_from_variant("USE_DEPRECATED_IO", "deprecated_io"),
        ]

        # oneapi ifort / ifx aggressively optimize floating point exception checks
        if self.spec.satisfies("%oneapi@2023:"):
            fflags = "-fp-model=precise -fp-speculation=safe"
            args.extend(["-DCMAKE_Fortran_FLAGS=%s" % fflags])

        return args
