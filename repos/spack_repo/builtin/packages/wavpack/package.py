# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class Wavpack(AutotoolsPackage):
    """Audio compression library and command-line tools for the WavPack format."""

    homepage = "https://www.wavpack.com/"
    url = "https://github.com/dbry/WavPack/releases/download/5.9.0/wavpack-5.9.0.tar.xz"

    license("BSD-3-Clause")

    version("5.9.0", sha256="b5291bc4e6d69ebbd3da3800c5bf4a70f19bb92679b23e09b3b612c1e648d1ff")

    depends_on("c", type="build")
    depends_on("iconv", type="link")

    def configure_args(self):
        args = []
        if self.spec.satisfies("%iconv=libiconv"):
            args.append("--enable-libiconv")
        else:
            args.append("--disable-libiconv")
        return args
