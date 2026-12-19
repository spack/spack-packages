# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class G4vg(CMakePackage):
    """Generate VecGeom geometry representations from in-memory Geant4 geometry."""

    homepage = "https://github.com/celeritas-project/g4vg"
    git = "https://github.com/celeritas-project/g4vg.git"
    url = "https://github.com/celeritas-project/g4vg/releases/download/v1.0.1/g4vg-1.0.1.tar.gz"

    maintainers("sethrj", "drbenmorgan")

    license("Apache-2.0", checked_by="sethrj")

    version("develop", branch="main", get_full_repo=True)

    version("1.1.0", sha256="681e127398f4ea4bb90d6b0830df130e775eb45da7001490e2fa1057c95ffb42")
    version("1.0.8", sha256="8a5800defa90aaaee2cd96af901e8e166c548eae98f911ef6d9618784a3038c4")
    version("1.0.7", sha256="fb70f509cc85b0d5311b70246e141ffdd47abf9b175cf95aa0fd1b75edae616e")
    version("1.0.6", sha256="81d6b2e79dcf32e4d3886966da2996924efe06f8e36ad5a6200b0bd153f690f5")
    version("1.0.5", sha256="fa44d071aaf95de596f7b22d2062830acd7e154a3bc9d67ad5a306eff64630d2")
    version(
        "1.0.4",
        sha256="ac38878aedaf9fe628f498290cf4fa6cdd21980b7b83663ce8ef3c8f3ff31cb2",
        deprecated=True,
    )
    version(
        "1.0.3",
        sha256="6f0920a9ad2e04a701bec636f117d4093be1e50761f091ec507efd078b659bcd",
        deprecated=True,
    )
    version(
        "1.0.2",
        sha256="daeb9263f2741c4a1073eb26f2e9fc10e89207c1ed3425da70db934069ff4160",
        deprecated=True,
    )
    version(
        "1.0.1",
        sha256="add7ce4bc37889cac2101323a997cea8574b18da6cbeffdab44a2b714d134e99",
        deprecated=True,
    )

    variant("debug", default=False, description="Enable runtime debug assertions")
    variant("shared", default=True, description="Build shared libraries")

    depends_on("cxx", type="build")

    depends_on("vecgeom@1.2.7:", when="@1.1:")
    depends_on("vecgeom@1.2.7:2.2", when="@1.0.5:1.0")
    depends_on("vecgeom@1.2.8:2.2", when="@:1.0.4")

    depends_on("geant4@10.5:")

    def cmake_args(self):
        define = self.define
        from_variant = self.define_from_variant
        args = [
            from_variant("BUILD_SHARED_LIBS", "shared"),
            from_variant("G4VG_DEBUG", "debug"),
            define("G4VG_BUILD_TESTS", False),
        ]

        # When building with C++20 and Ninja, clang installations that
        # lack clang-scan-deps (e.g., vanilla Ubuntu 24's clang-18) fail with
        # CMAKE_CXX_COMPILER_CLANG_SCAN_DEPS-NOTFOUND errors.
        # G4VG doesn't currently use C++20 modules, so we just disable
        # this capability.
        args.append(define("CMAKE_CXX_SCAN_FOR_MODULES", False))

        return args
