# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.perl import PerlPackage

from spack.package import *


class PerlInline(PerlPackage):
    """Write Perl Subroutines in Other Programming Languages"""

    homepage = "https://metacpan.org/pod/Inline"
    url = "http://search.cpan.org/CPAN/authors/id/I/IN/INGY/Inline-0.80.tar.gz"

    maintainers("robertexternbrink")

    license("Artistic-1.0-Perl OR GPL-1.0-or-later")

    version(
        "0.87",
        sha256="105e4271ace1c1b5a264d771ff111d8b928b256002888222862c7be9686f39c5",
        url="https://cpan.metacpan.org/authors/id/I/IN/INGY/Inline-0.87.tar.gz",
    )
    version("0.86", sha256="510a7de2d011b0db80b0874e8c0f7390010991000ae135cff7474df1e6d51e3a")
    version("0.80", sha256="7e2bd984b1ebd43e336b937896463f2c6cb682c956cbd2c311a464363d2ccef6")

    depends_on("perl-test-warn", type=("build", "run"))
