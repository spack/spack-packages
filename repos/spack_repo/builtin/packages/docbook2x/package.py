# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class Docbook2x(AutotoolsPackage):
    """Convert DocBook XML documents to Unix manual pages and Texinfo."""

    homepage = "https://docbook2x.sourceforge.net/"
    url = "https://downloads.sourceforge.net/project/docbook2x/docbook2x/0.8.8/docbook2X-0.8.8.tar.gz"

    license("MIT")

    version("0.8.8", sha256="4077757d367a9d1b1427e8d5dfc3c49d993e90deabc6df23d05cfe9cd2fcdc45")

    depends_on("c", type="build")

    with default_args(type=("build", "run")):
        depends_on("docbook-xml@4.5")
        depends_on("libiconv")
        depends_on("libxslt")
        depends_on("perl")
        depends_on("perl-xml-sax")
        depends_on("texinfo")

    def configure_args(self):
        # configure embeds these paths in the installed Perl scripts.
        return [
            "--with-xslt-processor=libxslt",
            f"--datadir={self.prefix.share}",
            f"ICONV={self.spec['libiconv'].prefix.bin.iconv}",
        ]
