# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.perl import PerlPackage

from spack.package import *


class PerlClone(PerlPackage):
    """Clone - recursively copy Perl datatypes"""

    homepage = "https://metacpan.org/pod/Clone"
    url = "https://cpan.metacpan.org/authors/id/G/GA/GARU/Clone-0.41.tar.gz"

    maintainers("robertexternbrink")

    license("GPL-1.0-or-later OR Artistic-1.0-Perl")

    version(
        "0.51",
        sha256="f17f66fec97dacca67ac9585701d2d079cfc80539fe6e8160c201c4e55f67507",
        url="https://cpan.metacpan.org/authors/id/A/AT/ATOOMIC/Clone-0.51.tar.gz",
    )
    version("0.46", sha256="aadeed5e4c8bd6bbdf68c0dd0066cb513e16ab9e5b4382dc4a0aafd55890697b")
    version("0.41", sha256="e8c056dcf4bc8889079a09412af70194a54a269689ba72edcd91291a46a51518")

    depends_on("c", type="build")
