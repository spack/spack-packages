# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.perl import PerlPackage

from spack.package import *


class PerlRegexpCommon(PerlPackage):
    """Regexp::Common - Provide commonly requested regular expressions"""

    homepage = "https://metacpan.org/pod/Regexp::Common"
    url = "https://cpan.metacpan.org/authors/id/A/AB/ABIGAIL/Regexp-Common-2017060201.tar.gz"

    maintainers("robertexternbrink")

    license("MIT OR Artistic-2.0")

    version(
        "2024080801", sha256="0677afaec8e1300cefe246b4d809e75cdf55e2cc0f77c486d13073b69ab4fbdd"
    )
    version(
        "2017060201", sha256="ee07853aee06f310e040b6bf1a0199a18d81896d3219b9b35c9630d0eb69089b"
    )
