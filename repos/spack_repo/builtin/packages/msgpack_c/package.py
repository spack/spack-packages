# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

import os

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class MsgpackC(CMakePackage):
    """A small, fast binary interchange format convertible to/from JSON"""

    homepage = "http://www.msgpack.org"
    url = "https://github.com/msgpack/msgpack-c/archive/cpp-3.0.1.tar.gz"

    maintainers("robertexternbrink")

    license("BSL-1.0")

    version("7.0.2", sha256="f720af974b72cda874c2c347d4bafef5385c4e7942a27b3c87d6fa482412d08c")
    version("3.1.1", sha256="bda49f996a73d2c6080ff0523e7b535917cd28c8a79c3a5da54fc29332d61d1e")
    version("3.0.1", sha256="1b834ab0b5b41da1dbfb96dd4a673f6de7e79dbd7f212f45a553ff9cc54abf3b")

    depends_on("c", type="build")  # generated
    depends_on("cxx", type="build")  # generated

    depends_on("boost", when="@4:")
    depends_on("cmake@2.8.0:", type="build")
    depends_on("cmake@3.5:", type="build", when="@7.0.2:")
    depends_on("googletest", type="test")
    depends_on("boost+test", type="test", when="@7.0.2:")
    depends_on("zlib-api", type="test", when="@7.0.2:")

    # Upstream now releases the C and C++ interfaces independently.
    resource(
        name="msgpack-cxx",
        url="https://github.com/msgpack/msgpack-c/archive/cpp-9.0.0.tar.gz",
        sha256="a72ff7471eb8adf8470a21aec33d70f184a20e215f167e2d4c38d56d9a377205",
        placement="msgpack-cxx",
        when="@7.0.2:",
    )
    patch("bundled-cxx.patch", when="@7.0.2:")

    def url_for_version(self, version):
        release = "c" if version >= Version("7.0.2") else "cpp"
        return f"https://github.com/msgpack/msgpack-c/archive/{release}-{version}.tar.gz"

    def cmake_args(self):
        args = [
            self.define("CMAKE_CXX_FLAGS", "-Wno-implicit-fallthrough"),
            self.define("CMAKE_C_FLAGS", "-Wno-implicit-fallthrough"),
            self.define("MSGPACK_BUILD_TESTS", self.run_tests),
        ]
        if self.spec.satisfies("@7.0.2:"):
            args.extend(
                [
                    self.define("CMAKE_INSTALL_LIBDIR", "lib"),
                    self.define("MSGPACK_BUILD_DOCS", False),
                    self.define("MSGPACK_CXX17", self.run_tests),
                ]
            )
        return args

    @run_after("install")
    def install_legacy_linker_names(self):
        if self.spec.satisfies("@7.0.2:"):
            with working_dir(self.prefix.lib):
                for suffix in (".a", ".so", ".dylib"):
                    library = "libmsgpack-c" + suffix
                    if os.path.isfile(library):
                        symlink(library, "libmsgpackc" + suffix)
