# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Kumi(CMakePackage):
    """KUMI - C++20 Tuple & Tuple-base Algorithms Library."""

    homepage = "https://jfalcou.github.io/kumi/"
    url = "https://github.com/jfalcou/kumi/archive/refs/tags/v5.0.tar.gz"
    maintainers("jfalcou")
    git = "https://github.com/jfalcou/kumi.git"

    license("BSL-1.0")

    version("main", branch="main")
    version("5.0", sha256="175569a39837988b6349f2bc7b7bab757c09d29e9503e20e188c9afa1c88e474")
    version("3.0", sha256="166b621e475935d2a3a195d13937a285060812c1fd7a95575a9c7b1dc425f2a1")
    version("2.1", sha256="34fc756780d463db35716e40eecd89b1505917926281262c74af425556a5260c")
    version("2.0", sha256="c9f2d2014d3513c57db4457c5a678c7adce1fa9bd061ee008847876f06dac355")
    version("1.0", sha256="d28be244e326b1c9f1651b47728af74bb6be80a7accd39f07441a246d49220f5")

    depends_on("cxx", type="build")  # generated
    depends_on("cmake@3.28:", type="build", when="@5.0:")
    # Versions 5.0 and later are built with copacabana. The packages installed here
    # replace the CPM downloads (see cmake_args).
    depends_on("copacabana@8:", type="build", when="@5.0:")
    # The 5.0 tests specialize tts::to_text, and no such specialization compiles with tts 4.
    depends_on("tts@:3", type="test", when="@5.0")
    depends_on("tts@4.1:", type="test", when="@5.1:")

    def cmake_args(self):
        args = [self.define("KUMI_BUILD_TEST", self.run_tests)]
        if self.spec.satisfies("@5.0:"):
            args.append(self.define("KUMI_BUILD_DOCUMENTATION", False))
        if self.spec.satisfies("@5.1:"):
            args += [
                self.define("KUMI_EXTERNAL_DEPENDENCIES", True),
                self.define("COPACABANA_SOURCE_DIR", self.spec["copacabana"].prefix),
            ]
        elif self.spec.satisfies("@5.0"):
            args += [
                self.define("CPM_COPACABANA_SOURCE", self.spec["copacabana"].prefix),
                self.define("CPM_LOCAL_PACKAGES_ONLY", True),
            ]
        return args

    def check(self):
        # `all` builds nothing in a header-only library; the unit tests hang off the
        # aggregate target copacabana defines for the project.
        with working_dir(self.build_directory):
            cmake("--build", ".", "--target", "kumi-test")
            ctest("--output-on-failure")
