# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems import autotools
from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Xdelta(CMakePackage, autotools.AutotoolsPackage):
    """Xdelta version 3 is a C library and command-line tool for delta
    compression using VCDIFF/RFC 3284 streams."""

    homepage = "http://xdelta.org/"
    url = "https://github.com/jmacd/xdelta/archive/v3.1.0.tar.gz"

    maintainers("robertexternbrink")

    version(
        "3.2.2",
        sha256="d839ae8c1f1bf5d0abfd66f152ec089a65a20d56c1f6d8d36cb7716a6c766d0e",
        url="https://github.com/jmacd/xdelta/releases/download/v3.2.2/xdelta3-3.2.2.tar.gz",
    )
    version("3.1.0", sha256="7515cf5378fca287a57f4e2fee1094aabc79569cfe60d91e06021a8fd7bae29d")
    version("3.0.11", sha256="28278a4d73127f3d2b00bbde179f8ee1f289ccd3f7f2ac7cd837f6580f90a7b7")
    version("3.0.10", sha256="a3f9c177ec2b91e6d8ec82ee7f0bcbbb2d18fed7d743d7577a990c01235e657d")

    depends_on("c", type="build")  # generated
    depends_on("cxx", type="build")  # generated

    build_system(
        conditional("cmake", when="@3.2.2:"),
        conditional("autotools", when="@:3.1"),
        default="cmake",
    )

    with when("build_system=autotools"):
        depends_on("autoconf", type="build")
        depends_on("automake", type="build")
        depends_on("libtool", type="build")
        depends_on("m4", type="build")
        depends_on("go")

    with when("build_system=cmake"):
        # FetchContent's EXCLUDE_FROM_ALL keeps the bundled library out of the install.
        depends_on("cmake@3.28:", type="build")
        depends_on("xz")

    resource(
        name="blake3",
        url="https://github.com/BLAKE3-team/BLAKE3/archive/refs/tags/1.8.5.tar.gz",
        sha256="220bd81286e2a0585beac66d41ac3f4c2c33ae8a4e339fc88cf22d5e00514fe9",
        placement="blake3",
        when="build_system=cmake",
    )

    def cmake_args(self):
        return [
            self.define("XD3_BUILD_TESTS", self.run_tests),
            self.define("XD3_LZMA_FETCH", False),
            self.define("XD3_LZMA_MODE", "on"),
            self.define(
                "FETCHCONTENT_SOURCE_DIR_BLAKE3", join_path(self.stage.source_path, "blake3")
            ),
        ]


class AutotoolsBuilder(autotools.AutotoolsBuilder):
    @property
    def configure_directory(self):
        return join_path(self.stage.source_path, "xdelta3")

    def autoreconf(self, pkg, spec, prefix):
        with working_dir(self.build_directory):
            bash = which("bash", required=True)
            bash(
                "-c",
                "aclocal && autoreconf --install && libtoolize && autoconf && "
                "automake --add-missing && automake",
            )
