# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.perl import PerlPackage

from spack.package import *


class PerlTextCsvXs(PerlPackage):
    """Comma-Separated Values manipulation routines"""

    homepage = "https://metacpan.org/pod/Text::CSV_XS"
    url = "https://cpan.metacpan.org/authors/id/H/HM/HMBRAND/Text-CSV_XS-1.53.tgz"

    maintainers("EbiArnie")

    license("Artistic-1.0-Perl OR GPL-1.0-or-later")

    version("1.65", sha256="4f0c16457c87def295a994e9c4ba397a8baafad96cefaf2d61483125f90ff974")
    version(
        "1.53",
        sha256="ba3231610fc755a69e14eb4a3c6d8cce46cc4fd32853777a6c9ce485a8878b42",
        deprecated=True,
    )

    depends_on("c", type="build")
    depends_on("perl@5.6.1:", type=("build", "link", "run", "test"))
    depends_on("perl@5.8.1:", type=("build", "link", "run", "test"), when="@1.63:")
