# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.makefile import MakefilePackage

from spack.package import *


class Snowball(MakefilePackage):
    """Compile and run the Snowball language's word stemming algorithms."""

    homepage = "https://snowballstem.org/"
    url = "https://github.com/snowballstem/snowball/archive/refs/tags/v3.2.1.tar.gz"

    license("BSD-3-Clause")

    version("3.2.1", sha256="78f19c30ce2a3c571db1a475dadfb341ac4fd9addafc411da88db94463b665c4")

    depends_on("c", type="build")
    depends_on("perl", type="build")

    conflicts("platform=windows")

    # AppStream links this static archive into its shared library.
    build_targets = ["all", "CPPFLAGS=-fPIC"]

    @property
    def libs(self):
        return find_libraries("libstemmer", self.prefix.lib, shared=False)

    def install(self, spec, prefix):
        mkdirp(prefix.bin, prefix.include, prefix.lib)
        install("snowball", prefix.bin)
        install("stemwords", prefix.bin)
        install("include/libstemmer.h", prefix.include)
        install("libstemmer.a", prefix.lib)
