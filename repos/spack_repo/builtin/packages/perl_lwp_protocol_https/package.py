# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.perl import PerlPackage

from spack.package import *


class PerlLwpProtocolHttps(PerlPackage):
    """Provide https support for LWP::UserAgent"""

    homepage = "https://metacpan.org/pod/LWP::Protocol::https"
    url = "https://cpan.metacpan.org/authors/id/O/OA/OALDERS/LWP-Protocol-https-6.14.tar.gz"

    maintainers("robertexternbrink")

    license("GPL-1.0-or-later OR Artistic-1.0-Perl")

    version(
        "6.17",
        sha256="361c7c1eee8cf66812958f975f26ef2e2272a0c6221d2043477cb9c22b8d1c23",
        url="https://cpan.metacpan.org/authors/id/O/OA/OALDERS/LWP-Protocol-https-6.17.tar.gz",
    )
    version("6.14", sha256="59cdeabf26950d4f1bef70f096b0d77c5b1c5a7b5ad1b66d71b681ba279cbb2a")
    # CVE-2014-3230 (medium) affects releases 6.04 through 6.06.
    version(
        "6.04",
        sha256="1ef67750ee363525cf729b59afde805ac4dc80eaf8d36ca01082a4d78a7af629",
        deprecated=True,
    )

    depends_on("perl-test-requiresinternet", when="@6.07:6.16", type="test")
    depends_on("perl-test-needs@0.002010:", when="@6.11:", type="test")
    depends_on("perl-io-socket-ssl", type=("build", "run"))
    depends_on("perl-io-socket-ssl@1.970:", when="@6.11:", type=("build", "run"))
    depends_on("perl-net-http", type=("build", "run"))
    depends_on("perl-mozilla-ca", when="@:6.10", type=("build", "run"))
    depends_on("perl-libwww-perl", type=("build", "run"))

    def url_for_version(self, version):
        if self.spec.satisfies("@6.07:"):
            return f"https://cpan.metacpan.org/authors/id/O/OA/OALDERS/LWP-Protocol-https-{version}.tar.gz"
        else:
            return f"http://search.cpan.org/CPAN/authors/id/G/GA/GAAS/LWP-Protocol-https-{version}.tar.gz"
