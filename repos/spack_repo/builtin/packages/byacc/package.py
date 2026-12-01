# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class Byacc(AutotoolsPackage):
    """Berkeley Yacc is an LALR(1) parser generator.  Berkeley Yacc has
    been made as compatible as possible with AT&T Yacc.  Berkeley Yacc
    can accept any input specification that conforms to the AT&T Yacc
    documentation. Specifications that take advantage of undocumented
    features of AT&T Yacc will probably be rejected."""

    homepage = "https://invisible-island.net/byacc/byacc.html"
    url = "ftp://ftp.invisible-island.net/pub/byacc/byacc-20210808.tgz"

    maintainers("robertexternbrink")

    license("Public-Domain")

    # Check FTP directory ftp://ftp.invisible-island.net/byacc/ to find the latest version
    version(
        "20260126",
        sha256="b618c5fb44c2f5f048843db90f7d1b24f78f47b07913c8c7ba8c942d3eb24b00",
        url="https://www.invisible-island.net/archives/byacc/byacc-20260126.tgz",
    )
    version("20210808", sha256="f158529be9d0594263c7f11a87616a49ea23e55ac63691252a2304fbbc7d3a83")

    provides("yacc")

    depends_on("c", type="build")
    depends_on("m4", type="build")
    depends_on("autoconf", type="build")
    depends_on("automake", type="build")
    depends_on("libtool", type="build")
