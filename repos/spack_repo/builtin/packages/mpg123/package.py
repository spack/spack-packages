# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class Mpg123(AutotoolsPackage):
    """MPEG audio decoder library and command-line player."""

    homepage = "https://www.mpg123.de/"
    url = "https://www.mpg123.de/download/mpg123-1.34.1.tar.bz2"

    license("LGPL-2.1-only")

    version("1.34.1", sha256="e96ff1978a60511fa2e23c06bcd056d81f57e2a11de7d3dcbbaca71975fcb0ad")

    variant("programs", default=True, description="Build the player and audio output tools")

    depends_on("c", type="build")
    depends_on("pkgconfig", type="build")
    depends_on("alsa-lib", when="platform=linux +programs")

    def configure_args(self):
        if self.spec.satisfies("~programs"):
            return ["--disable-components", "--enable-libmpg123"]
        if self.spec.satisfies("platform=linux"):
            return ["--with-audio=alsa"]
        return []
