# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Tts(CMakePackage):
    """TTS - Tiny Test System, a C++20 unit test library for numerical code."""

    homepage = "https://jfalcou.github.io/tts/"
    url = "https://github.com/jfalcou/tts/archive/refs/tags/3.0.tar.gz"
    git = "https://github.com/jfalcou/tts.git"

    maintainers("jfalcou")

    license("BSL-1.0")

    version("main", branch="main")
    version("3.0", sha256="3954fb40a2d444bc935ecf2d439ed72d3c72eae9ec1b021fc99b469166bf57cd")

    depends_on("cxx", type="build")
    depends_on("cmake@3.22:", type="build")
    # The build is written with copacabana, which CPM fetches at configure time; the
    # prefix installed here is handed to CPM instead, see cmake_args.
    depends_on("copacabana", type="build")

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
        return [
            self.define("CPM_SOURCE_CACHE", join_path(self.stage.source_path, "spack-cpm-cache")),
            self.define("CPM_COPACABANA_SOURCE", self.spec["copacabana"].prefix),
            self.define("CPM_LOCAL_PACKAGES_ONLY", True),
            self.define("TTS_BUILD_TEST", self.run_tests),
            self.define("TTS_BUILD_DOCUMENTATION", False),
        ]

    def check(self):
        # `all` builds nothing in a header-only library; the unit tests hang off the
        # aggregate target copacabana defines for the project.
        with working_dir(self.build_directory):
            cmake("--build", ".", "--target", "tts-test", "--parallel", str(make_jobs))
            ctest("--output-on-failure", "--parallel", str(make_jobs))
