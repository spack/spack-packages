# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Raberu(CMakePackage):
    """RABERU - a C++20 library for named, typed and defaulted keyword arguments."""

    homepage = "https://jfalcou.github.io/raberu/"
    url = "https://github.com/jfalcou/raberu/archive/refs/tags/v3.0.0.tar.gz"
    git = "https://github.com/jfalcou/raberu.git"

    maintainers("jfalcou")

    license("MIT", when="@:1")
    license("BSL-1.0", when="@2:")

    version("main", branch="main")
    version("3.0.0", sha256="f76f4319b1da42e55840b88d6bff35f5ca4e5f4f37170cd00766fb2a59d8d140")
    version("2.0.0", sha256="35502659f5c869880ee039ee195249a4f7ae816aa5eb9f28f30e3e729e83537b")
    version("1.1.1", sha256="82a3c6d0fd11606a80c30a0fa6e87ed8326dfbfb64db7aa3e822f1c13a526027")
    version("1.1", sha256="48a16761ba27493544b48c3550dc306c015443a0d12d725d73bf148ee97a49d8")
    version("1.0", sha256="ed31cf2ced4cff6265e20d65b743116bc4d6de5ee1bf5718ea33a94c7c7fa9f7")

    depends_on("cxx", type="build")
    depends_on("cmake@3.12:", type="build")
    depends_on("cmake@3.22:", type="build", when="@2:")
    # Since 2.0 the build is written with copacabana, which CPM fetches at configure time;
    # the prefix installed here is handed to CPM instead, see cmake_args.
    depends_on("copacabana", type="build", when="@2:")
    depends_on("tts", type="test", when="@2:")

    def patch(self):
        if self.spec.satisfies("@=1.0") or self.spec.satisfies("@=1.1"):
            # The 1.0 and 1.1 tarballs ship a single include/raberu.hpp; their install rule
            # names the include/raberu directory that only later versions have.
            filter_file(
                "install(DIRECTORY ${PROJECT_SOURCE_DIR}/include/raberu TYPE INCLUDE)",
                "install(FILES ${PROJECT_SOURCE_DIR}/include/raberu.hpp TYPE INCLUDE)",
                "CMakeLists.txt",
                string=True,
            )

    def cmake_args(self):
        args = [
            # The 1.x test suites fetch TTS themselves at configure time, so only 2.0 and later
            # run them.
            self.define("RABERU_BUILD_TEST", self.run_tests and self.spec.satisfies("@2:")),
        ]
        if self.spec.satisfies("@2:"):
            args += [
                self.define("CPM_COPACABANA_SOURCE", self.spec["copacabana"].prefix),
                self.define("CPM_LOCAL_PACKAGES_ONLY", True),
                self.define("RABERU_BUILD_DOCUMENTATION", False),
            ]
        return args

    def check(self):
        # `all` builds nothing in a header-only library; the unit tests hang off the
        # aggregate target copacabana defines for the project.
        if self.spec.satisfies("@:1"):
            return
        with working_dir(self.build_directory):
            cmake("--build", ".", "--target", "raberu-test", "--parallel", str(make_jobs))
            ctest("--output-on-failure", "--parallel", str(make_jobs))
