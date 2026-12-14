# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from shlex import quote

from spack_repo.builtin.build_systems.makefile import MakefilePackage

from spack.package import *


class Mandoc(MakefilePackage):
    """Portable compiler and viewer for mdoc and man manual pages."""

    homepage = "https://mandoc.bsd.lv/"
    url = "https://mandoc.bsd.lv/snapshots/mandoc-1.14.6.tar.gz"

    license("ISC AND BSD-2-Clause AND BSD-3-Clause")

    version("1.14.6", sha256="8bf0d570f01e70a6e124884088870cbed7537f36328d512909eb10cd53179d9c")

    depends_on("c", type="build")
    depends_on("zlib-api")

    def edit(self, spec, prefix):
        with open("configure.local", "w", encoding="utf-8") as config:
            config.write(f"CC={quote(spack_cc)}\n")
            config.write(f"PREFIX={quote(str(prefix))}\n")
            config.write(f"MANDIR={quote(str(prefix.share.man))}\n")
        Executable("./configure")()
