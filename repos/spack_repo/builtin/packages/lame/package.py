# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class Lame(AutotoolsPackage):
    """LAME is a high quality MPEG Audio Layer III (MP3) encoder licensed
    under the LGPL."""

    homepage = "https://lame.sourceforge.net/"
    url = "https://download.sourceforge.net/project/lame/lame/3.100/lame-3.100.tar.gz"

    license("LGPL-2.0-or-later")

    version("4.1", sha256="9e429838b6f7d222c1c8b13aba22adf51a3dbb5e85ef835a1a9dc3d17967bb11")
    version(
        "3.100",
        sha256="ddfe36cab873794038ae2c1210557ad34857a4b6bdc515785d1da9e175b1da1e",
        deprecated=True,
    )

    depends_on("c", type="build")  # generated
    depends_on("cxx", type="build")  # generated

    depends_on("nasm", type="build", when="@:4.0")
    depends_on("pkgconfig", type="build", when="@3.101:")
    depends_on("mpg123@1.26.0:", when="@3.101:")

    def configure_args(self):
        args = ["--enable-mp3rtp", "--disable-static"]
        return args
