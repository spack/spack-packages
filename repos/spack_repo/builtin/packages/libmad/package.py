# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage
from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Libmad(CMakePackage, AutotoolsPackage):
    """MAD is a high-quality MPEG audio decoder."""

    homepage = "https://codeberg.org/tenacityteam/libmad"
    url = "ftp://ftp.mars.org/pub/mpeg/libmad-0.15.1b.tar.gz"
    list_url = "ftp://ftp.mars.org/pub/mpeg/"

    maintainers("robertexternbrink")

    license("GPL-2.0-or-later")

    version(
        "0.16.5",
        sha256="f401b2ccf49c26ad0c3a6ef0179b1cbbff2406338b0603bb2033e6dcaf706114",
        url="https://codeberg.org/tenacityteam/libmad/releases/download/0.16.5/libmad-0.16.5.tar.gz",
    )
    version("0.15.1b", sha256="bbfac3ed6bfbc2823d3775ebb931087371e142bb0e9bb1bee51a76a6e0078690")

    build_system(
        conditional("cmake", when="@0.16.5:"),
        conditional("autotools", when="@:0.15"),
        default="cmake",
    )

    depends_on("c", type="build")  # generated

    with when("build_system=cmake"):
        depends_on("cmake@3.10:", type="build")
        depends_on("cxx", type="build")  # CMake project() also probes C++

    with when("build_system=autotools"):
        depends_on("autoconf", type="build")
        depends_on("automake", type="build")
        depends_on("libtool", type="build")
        depends_on("m4", type="build")

    patch("arm-cmake-operator.patch", when="@0.16.5")

    # Patch orignally from here, adapted to create missing files:
    # https://www.linuxfromscratch.org/blfs/view/svn/multimedia/libmad.html
    patch("libmad-0.15.1b.patch", when="@0.15.1b")

    force_autoreconf = True

    def cmake_args(self):
        # Keep the exported mad_version array compatible with older clients.
        return [self.define("PAD_VERSION_STRING", True)]
