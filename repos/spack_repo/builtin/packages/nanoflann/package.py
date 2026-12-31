# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Nanoflann(CMakePackage):
    """a C++ header-only library for Nearest Neighbor (NN) search wih KD-trees."""

    homepage = "https://github.com/jlblancoc/nanoflann"

    def url_for_version(self, version):
        prefix = "" if version >= Version("1.10.1") else "v"
        return f"https://github.com/jlblancoc/nanoflann/archive/{prefix}{version}.tar.gz"

    license("BSD-2-Clause")

    version("2.0.2", sha256="b1e7c95852576742ba9fd83392f19c1ba25e7ad13252f66b18c294e183feaf1a")

    version("1.5.5", sha256="fd28045eabaf0e7f12236092f80905a1750e0e6b580bb40eadd64dc4f75d641d")
    version("1.5.4", sha256="a7f64d0bdff42614c561e52680b16de46c0edac9719f21f935c5e1f8b0654afc")
    version("1.4.3", sha256="cbcecf22bec528a8673a113ee9b0e134f91f1f96be57e913fa1f74e98e4449fa")
    version("1.2.3", sha256="5ef4dfb23872379fe9eb306aabd19c9df4cae852b72a923af01aea5e8d7a59c3")

    depends_on("c", type="build")
    depends_on("cxx", type="build")

    def patch(self):
        filter_file("-mtune=native", "", "CMakeLists.txt")

    def cmake_args(self):
        args = ["-DBUILD_SHARED_LIBS=ON"]
        return args
