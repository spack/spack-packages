# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.perl import PerlPackage

from spack.package import *


class PerlUri(PerlPackage):
    """Uniform Resource Identifiers (absolute and relative)"""

    homepage = "https://metacpan.org/pod/URI"
    url = "https://cpan.metacpan.org/authors/id/O/OA/OALDERS/URI-5.40.tar.gz"

    skip_modules = ["URI::urn::isbn"]  # required missing Business::ISBN

    license("GPL-1.0-or-later OR Artistic-1.0-Perl")

    version("5.40", sha256="ef5d2ef099a1a24a6e83ffe543de73337805d3d39c00b84fa205d725ad1a1b63")
    # CVE-2026-19953 (medium) affects URI before 5.36.
    version(
        "5.08",
        sha256="7e2c6fe3b1d5947da334fa558a96e748aaa619213b85bcdce5b5347d4d26c46e",
        deprecated=True,
    )
    version(
        "1.72",
        sha256="35f14431d4b300de4be1163b0b5332de2d7fbda4f05ff1ed198a8e9330d40a32",
        deprecated=True,
    )
    version(
        "1.71",
        sha256="9c8eca0d7f39e74bbc14706293e653b699238eeb1a7690cc9c136fb8c2644115",
        deprecated=True,
    )

    depends_on("perl-mime-base32", when="@5.29:", type=("build", "run"))
    depends_on("perl-test-needs", type=("build", "test"))

    def url_for_version(self, version):
        if version < Version("1.75") or version == Version("5.08"):
            return f"https://cpan.metacpan.org/authors/id/E/ET/ETHER/URI-{version}.tar.gz"
        if Version("5.18") <= version < Version("5.20"):
            return f"https://cpan.metacpan.org/authors/id/S/SI/SIMBABQUE/URI-{version}.tar.gz"
        return super().url_for_version(version)
