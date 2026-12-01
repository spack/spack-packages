# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.perl import PerlPackage

from spack.package import *


class PerlJson(PerlPackage):
    """JSON (JavaScript Object Notation) encoder/decoder"""

    homepage = "https://metacpan.org/pod/JSON"
    url = "https://cpan.metacpan.org/authors/id/I/IS/ISHIGAKI/JSON-2.97001.tar.gz"

    maintainers("robertexternbrink")

    license("GPL-1.0-or-later OR Artistic-1.0-Perl")

    version("4.11", sha256="713bdbe724dbb915ed50265ffe47e079a511980cb2427aa19076788bb64c3182")
    version("4.10", sha256="df8b5143d9a7de99c47b55f1a170bd1f69f711935c186a6dc0ab56dd05758e35")
    version("2.97001", sha256="e277d9385633574923f48c297e1b8acad3170c69fa590e31fa466040fc6f8f5a")

    variant(
        "json-xs",
        default=True,
        description="""Makes the preferred backend JSON::XS available to avoid defaulting to the
        slower JSON::PP""",
    )

    depends_on("perl-scalar-list-utils@1.08:", type=("build", "run"), when="@4.11:")
    depends_on("perl-test-more@0.88:", type=("build", "run"), when="@4.11:")
    depends_on("perl-json-xs", when="+json-xs", type=("run"))
