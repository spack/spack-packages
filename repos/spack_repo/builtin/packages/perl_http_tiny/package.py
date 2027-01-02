# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)
from spack_repo.builtin.build_systems.perl import PerlPackage

from spack.package import *


class PerlHttpTiny(PerlPackage):
    """HTTP::Tiny: A small, simple, correct HTTP/1.1 client perl module"""

    homepage = "https://github.com/Perl-Toolchain-Gang/HTTP-Tiny"
    url = "https://cpan.metacpan.org/authors/id/D/DA/DAGOLDEN/HTTP-Tiny-0.088.tar.gz"

    maintainers("teaguesterling")

    # Stated: same as perl5
    license("Artistic-1.0-Perl OR GPL-1.0-or-later", checked_by="teaguesterling")

    version("0.096", sha256="1df1a8caecbf97a2cbe002a655e0fe21d4cd5bbee9e40656a3a602423f98eaef")

    # CVE-2026-7010, CVE-2026-7017
    version(
        "0.088",
        sha256="7ce6367e861883b6868d6dd86168af33524717d8cc94100c2abf9bd86a82b4d8",
        deprecated=True,
    )
    version(
        "0.086",
        sha256="c616e0ff9ec808a7a92f47edb7d017fc45ef0c2cddd21a9bab194096cb6b7b32",
        deprecated=True,
    )

    with default_args(type=("build", "run")):
        depends_on("perl-carp")

    def url_for_version(self, version):
        if version >= Version("0.089"):
            author = "H/HA/HAARG"
        else:
            author = "D/DA/DAGOLDEN"
        return f"https://cpan.metacpan.org/authors/id/{author}/HTTP-Tiny-{version}.tar.gz"
