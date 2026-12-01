# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.perl import PerlPackage

from spack.package import *


class PerlMathRound(PerlPackage):
    """Math::Round - Perl extension for rounding numbers"""

    homepage = "https://metacpan.org/pod/Math::Round"
    url = "https://cpan.metacpan.org/authors/id/G/GR/GROMMEL/Math-Round-0.07.tar.gz"

    maintainers("robertexternbrink")

    version(
        "0.08",
        sha256="7b4d2775ad3b859a5fd61f7f3fc5cfba42b1a10df086d2ed15a0ae712c8fd402",
        url="https://cpan.metacpan.org/authors/id/N/NE/NEILB/Math-Round-0.08.tar.gz",
    )
    version("0.07", sha256="73a7329a86e54a5c29a440382e5803095b58f33129e61a1df0093b4824de9327")
