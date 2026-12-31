# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.perl import PerlPackage

from spack.package import *


class PerlClonePp(PerlPackage):
    """Recursively copy Perl datatypes"""

    homepage = "https://metacpan.org/pod/Clone::PP"
    url = "https://cpan.metacpan.org/authors/id/N/NE/NEILB/Clone-PP-1.08.tar.gz"

    maintainers("EbiArnie")

    license("GPL-1.0-or-later OR Artistic-1.0-Perl")

    version("1.09", sha256="4bb44697ef82105bd8d6204e550796a1eea89ce7108a98e0b7bf3ae4700d1c34")
    version("1.08", sha256="57203094a5d8574b6a00951e8f2399b666f4e74f9511d9c9fb5b453d5d11f578")

    depends_on("perl@5.6.0:", type=("build", "link", "run", "test"))
