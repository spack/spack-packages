# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.perl import PerlPackage

from spack.package import *


class PerlConfigInifiles(PerlPackage):
    """A module for reading .ini-style configuration files."""

    homepage = "https://metacpan.org/pod/Config::IniFiles"
    url = "https://cpan.metacpan.org/authors/id/S/SH/SHLOMIF/Config-IniFiles-3.000003.tar.gz"

    maintainers("EbiArnie")

    license("Artistic-1.0-Perl OR GPL-1.0-or-later")

    version("3.003000", sha256="4f6f8eb0c4efbc9398a0f1ef0c97fb7704eee4ccd90af1a31dda32854aa81164")

    # CVE-2026-11527 was fixed in 3.001000.
    version(
        "3.000003",
        sha256="3c457b65d98e5ff40bdb9cf814b0d5983eb0c53fb8696bda3ba035ad2acd6802",
        deprecated=True,
    )

    depends_on("perl@5.8.0:", type=("build", "link", "run", "test"))
    depends_on("perl-io-stringy", type=("build", "run", "test"))
