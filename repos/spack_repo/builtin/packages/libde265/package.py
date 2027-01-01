# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Libde265(CMakePackage):
    """libde265 is an open source implementation of the h.265 video codec.

    It is written from scratch and has a plain C API to enable
    a simple integration into other software."""

    homepage = "https://www.libde265.org"
    url = "https://github.com/strukturag/libde265/archive/refs/tags/v1.0.9.tar.gz"

    maintainers("benkirk")

    license("LGPL-3.0-or-later")

    version("1.1.3", sha256="189baa08fd6d2dd34db099de411bd6b2e6bd5eb88e81236a3d0fa3826b9715c4")
    version(
        "1.0.16",
        sha256="ed12c931759c1575848832f70db5071a001ac813db4e4f568ee08aef6e234d4e",
        deprecated=True,
    )
    version(
        "1.0.15",
        sha256="d4e55706dfc5b2c5c9702940b675ce2d3e7511025c6894eaddcdbaf0b15fd3f3",
        deprecated=True,
    )

    depends_on("c", type="build")
    depends_on("cxx", type="build")

    depends_on("cmake@3.13:", type="build")
    depends_on("cmake@3.16.3:", type="build", when="@1.0.17:")

    with when("@1.0.17:"):
        conflicts("%cxx=gcc@:6", msg="libde265 requires a C++17 compiler.")
        conflicts("%cxx=llvm@:4", msg="libde265 requires a C++17 compiler.")
