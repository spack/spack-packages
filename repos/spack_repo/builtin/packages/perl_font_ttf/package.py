# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.perl import PerlPackage

from spack.package import *


class PerlFontTtf(PerlPackage):
    """Perl module for TrueType Font hacking"""

    homepage = "https://metacpan.org/pod/Font::TTF"
    url = "http://search.cpan.org/CPAN/authors/id/B/BH/BHALLISSY/Font-TTF-1.06.tar.gz"

    version("1.07", sha256="7556b1419cd9586cedb2e415e00efa7349a2f52b50d7a5905c869b12ed3d9d30")
    version("1.06", sha256="4b697d444259759ea02d2c442c9bffe5ffe14c9214084a01f743693a944cc293")

    with default_args(type=("build", "run")):
        depends_on("perl-io-string")
        depends_on("perl-class-tiny", when="@1.07:")
        depends_on("perl-clone", when="@1.07:")
