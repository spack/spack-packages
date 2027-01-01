# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.perl import PerlPackage

from spack.package import *


class PerlDataDump(PerlPackage):
    """Pretty printing of data structures"""

    homepage = "https://metacpan.org/pod/Data::Dump"
    url = "https://cpan.metacpan.org/authors/id/G/GA/GARU/Data-Dump-1.25.tar.gz"

    maintainers("EbiArnie")

    license("Artistic-1.0-Perl OR GPL-1.0-or-later")

    version("1.28", sha256="2ce73373892b9b70170678530dac192ec3dfe9148bb06fec7becba536fc040df")

    # CVE-2026-133443 was fixed in 1.26.
    version(
        "1.25",
        sha256="a4aa6e0ddbf39d5ad49bddfe0f89d9da864e3bc00f627125d1bc580472f53fbd",
        deprecated=True,
    )

    depends_on("perl@5.6.0:", type=("build", "link", "run", "test"))
