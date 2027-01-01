# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cargo import CargoPackage

from spack.package import *


class Yazi(CargoPackage):
    """Blazing fast terminal file manager written in Rust, based on async I/O."""

    homepage = "https://yazi-rs.github.io"
    url = "https://github.com/sxyazi/yazi/archive/refs/tags/v26.9.1.tar.gz"

    maintainers("spagootie")

    license("MIT", checked_by="spagootie")

    version("26.9.1", sha256="66857f1b670469daf258edd0bb2ea51d9ad3e2cab4eea9684028c80059fd6862")
    version("26.8.15", sha256="60bd4ca56398f0f6ea6dcf88cc18e325583bf5328aeec51d396070944a9495c8")
    version("26.5.6", sha256="a18445df86a20068f7b17609d12d6f635de488958579ae7a2b143a244ba7e63f")
    version("26.1.22", sha256="83b8a1bf166bfcb54b44b966fa3f34afa7c55584bf81d29275a1cdd99d1c9c4c")
    version("26.1.4", sha256="17839410a2865dc6ddb40da4b034dbf2729602fc325d07ad4df7dbc354c94c9e")
    version("25.12.29", sha256="95d426eb933837bc499d3cddadaf845b919586d0105ffb831dcd5e085f73fd6c")
    version("25.5.31", sha256="4d005e7c3f32b5574d51ab105597f3da3a4be2f7b5cd1bcb284143ad38253ed4")
    version("25.5.28", sha256="6d6258d68f3e453be8b9ba966073d52af893149f04c790d6d8fe6f2597e26b4f")
    version("25.4.8", sha256="b001df58df5276587eecb89ed90e8ea7a2bf738819ccb1afc722355fa2c56eae")

    depends_on("c", type="build")
    depends_on("rust", type="build")
    depends_on("gmake", type="build")
    depends_on("file", type="run")

    def build(self, spec, prefix):
        cargo = which("cargo", required=True)
        cargo("build", "--release", "--locked")

    def install(self, spec, prefix):
        mkdirp(prefix.bin)
        install("target/release/yazi", prefix.bin)
        install("target/release/ya", prefix.bin)
