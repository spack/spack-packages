# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.perl import PerlPackage

from spack.package import *


class PerlWwwRobotrules(PerlPackage):
    """Database of robots.txt-derived permissions"""

    homepage = "http://deps.cpantesters.org/?module=WWW%3A%3ARobotRules;perl=latest"
    url = "http://search.cpan.org/CPAN/authors/id/G/GA/GAAS/WWW-RobotRules-6.02.tar.gz"

    maintainers("robertexternbrink")

    version(
        "6.03",
        sha256="8522b532935a11bfa688c2e113bac66729df4851be50c2c26d4b06f45fade472",
        url="https://cpan.metacpan.org/authors/id/O/OA/OALDERS/WWW-RobotRules-6.03.tar.gz",
    )
    # The original GAAS archive predates the upstream cache security fixes.
    version(
        "6.02",
        sha256="46b502e7a288d559429891eeb5d979461dd3ecc6a5c491ead85d165b6e03a51e",
        deprecated=True,
    )

    depends_on("perl-uri@1.10:", type=("build", "run"))
