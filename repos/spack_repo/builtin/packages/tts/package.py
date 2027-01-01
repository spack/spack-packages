# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Tts(CMakePackage):
    """TTS - Tiny Test System, a C++20 unit test library for numerical code."""

    homepage = "https://jfalcou.github.io/tts/"
    url = "https://github.com/jfalcou/tts/archive/refs/tags/4.1.tar.gz"
    git = "https://github.com/jfalcou/tts.git"

    maintainers("jfalcou")

    license("BSL-1.0")

    version("main", branch="main")
    version("4.1", sha256="21d6146a2200a30f19c32d84c3636cacb369f58a93eb8935d6efa91a9ed273b0")
    version("4.0", sha256="9e4e83d29bba56c5f68b5ab44d1f1851349abb98f4af5139ceff87328890b97e")
    version("3.0", sha256="3954fb40a2d444bc935ecf2d439ed72d3c72eae9ec1b021fc99b469166bf57cd")

    depends_on("cxx", type="build")
    depends_on("cmake@3.22:", type="build")
    depends_on("cmake@3.28:", type="build", when="@4:")
    # The build is written with copacabana. The prefix installed here replaces the CPM
    # download (see cmake_args).
    depends_on("copacabana", type="build")
    depends_on("copacabana@8:", type="build", when="@4:")

    # 3.0 downloads this file at configure time
    resource(
        name="cpm-cmake",
        url="https://github.com/cpm-cmake/CPM.cmake/releases/download/v0.40.2/CPM.cmake",
        sha256="c8cdc32c03816538ce22781ed72964dc864b2a34a310d3b7104812a5ca2d835d",
        expand=False,
        destination="spack-cpm-cache/cpm",
        placement={"CPM.cmake": "CPM_0.40.2.cmake"},
        when="@3.0",
    )

    def cmake_args(self):
        args = [
            self.define("TTS_BUILD_TEST", self.run_tests),
            self.define("TTS_BUILD_DOCUMENTATION", False),
        ]
        if self.spec.satisfies("@4.1:"):
            args += [
                self.define("TTS_EXTERNAL_DEPENDENCIES", True),
                self.define("COPACABANA_SOURCE_DIR", self.spec["copacabana"].prefix),
            ]
        else:
            args += [
                self.define(
                    "CPM_SOURCE_CACHE", join_path(self.stage.source_path, "spack-cpm-cache")
                ),
                self.define("CPM_COPACABANA_SOURCE", self.spec["copacabana"].prefix),
                self.define("CPM_LOCAL_PACKAGES_ONLY", True),
            ]
        return args

    def check(self):
        # `all` builds nothing in a header-only library; the unit tests hang off the
        # aggregate target copacabana defines for the project.
        with working_dir(self.build_directory):
            cmake("--build", ".", "--target", "tts-test")
            ctest("--output-on-failure")
