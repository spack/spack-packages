# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class Hyphen(AutotoolsPackage):
    """A library of text hyphenation."""

    homepage = "https://hunspell.github.io"
    url = "https://downloads.sourceforge.net/hunspell/hyphen-2.8.8.tar.gz"
    git = "https://github.com/hunspell/hyphen.git"

    maintainers("robertexternbrink")

    version("master", branch="master")
    version(
        "2.8.10",
        sha256="a51c876e588108695e88450310d9b3ea9d94d30bcd455c9a2bad2ffed09c1160",
        url="https://github.com/hunspell/hyphen/releases/download/v2.8.10/hyphen-2.8.10.tar.gz",
    )
    version(
        "2.8.8",
        sha256="304636d4eccd81a14b6914d07b84c79ebb815288c76fe027b9ebff6ff24d5705",
        deprecated=True,
    )

    depends_on("c", type="build")  # generated

    depends_on("m4", type="build")
    depends_on("autoconf", type="build")
    depends_on("automake", type="build")
    depends_on("libtool", type="build")
