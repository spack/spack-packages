# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class Libpaper(AutotoolsPackage):
    """The paper library and accompanying files are intended to provide a
    simple way for applications to take actions based on a system- or
    user-specified paper size."""

    homepage = "https://github.com/rrthomas/libpaper"
    url = "https://deb.debian.org/debian/pool/main/libp/libpaper/libpaper_1.1.28.tar.gz"

    maintainers("robertexternbrink")

    license("LGPL-2.1-or-later", when="@:1")
    license("GPL-2.0-only AND GPL-3.0-or-later AND LGPL-2.1-or-later", when="@2:")

    version(
        "2.2.8",
        sha256="1e330571690191874eca415ec76889dd11bab9887a2302d6a3665cd081c4d77b",
        url="https://github.com/rrthomas/libpaper/releases/download/v2.2.8/libpaper-2.2.8.tar.gz",
    )
    version("1.1.29", sha256="26330e21e9a3124658d515fd850b0cde546ff42d89b2596a5264c5f1677f0547")
    version("1.1.28", sha256="c8bb946ec93d3c2c72bbb1d7257e90172a22a44a07a07fb6b802a5bb2c95fddc")

    depends_on("c", type="build")  # generated

    depends_on("autoconf", type="build")
    depends_on("autoconf@2.71:", when="@2.2.8:", type="build")
    depends_on("automake", type="build")
    depends_on("libtool", type="build")
    depends_on("m4", type="build")
    depends_on("help2man", when="@2.2.8:", type="build")
    depends_on("perl", when="@2.2.8:", type="build")

    def configure_args(self):
        if self.spec.satisfies("@2.2.8:"):
            return ["--enable-relocatable"]
        return []
