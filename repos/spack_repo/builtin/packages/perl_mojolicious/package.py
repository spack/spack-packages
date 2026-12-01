# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.perl import PerlPackage

from spack.package import *


class PerlMojolicious(PerlPackage):
    """Real-time web framework"""

    homepage = "https://metacpan.org/pod/Mojolicious"
    url = "https://cpan.metacpan.org/authors/id/S/SR/SRI/Mojolicious-9.35.tar.gz"

    maintainers("EbiArnie")

    license("Artistic-2.0")

    version(
        "9.54",
        sha256="8568cdd99a2a7efd568920c504f00a2e5a86f063b7fd1c89552533b5309773bd",
        url="https://cpan.metacpan.org/authors/id/S/SR/SRI/Mojolicious-9.54.tar.gz",
    )
    version(
        "9.35",
        sha256="6a4a446ee07fca7c6db72f5d817540d6833009cb8de7cce4c6fb24a15ee7d46b",
        deprecated=True,
    )

    depends_on("perl@5.16.0:", type=("build", "link", "run", "test"))
