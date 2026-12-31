# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.perl import PerlPackage

from spack.package import *


class PerlHtmlParser(PerlPackage):
    """HTML parser class"""

    homepage = "https://metacpan.org/pod/HTML::Parser"
    url = "https://cpan.metacpan.org/authors/id/O/OA/OALDERS/HTML-Parser-3.87.tar.gz"

    license("GPL-1.0-or-later OR Artistic-1.0-Perl")

    version("3.87", sha256="04342b30b3b1675041b28cfecb693a3d3a0c051587cc40b746a7f9a72a7e3b8a")

    # CVE-2026-8829 was fixed in 3.84.
    version(
        "3.72",
        sha256="ec28c7e1d9e67c45eca197077f7cdc41ead1bb4c538c7f02a3296a4bb92f608b",
        deprecated=True,
    )

    depends_on("c", type="build")  # generated

    depends_on("perl-html-tagset", type=("build", "run"))
    depends_on("perl-http-message", when="@3.74:", type=("build", "run"))
    depends_on("perl-uri", when="@3.74:", type=("build", "run"))

    def url_for_version(self, version):
        if version < Version("3.73"):
            return f"https://cpan.metacpan.org/authors/id/G/GA/GAAS/HTML-Parser-{version}.tar.gz"
        if version < Version("3.76"):
            return (
                f"https://cpan.metacpan.org/authors/id/C/CA/CAPOEIRAB/HTML-Parser-{version}.tar.gz"
            )
        return super().url_for_version(version)
