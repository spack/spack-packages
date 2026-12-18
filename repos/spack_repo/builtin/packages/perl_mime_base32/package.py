# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.perl import PerlPackage

from spack.package import *


class PerlMimeBase32(PerlPackage):
    """Encode and decode Base32 data."""

    homepage = "https://metacpan.org/pod/MIME::Base32"
    url = "https://cpan.metacpan.org/authors/id/R/RE/REHSACK/MIME-Base32-1.303.tar.gz"

    license("Artistic-1.0-Perl OR GPL-1.0-or-later")

    version("1.303", sha256="ab21fa99130e33a0aff6cdb596f647e5e565d207d634ba2ef06bdbef50424e99")
