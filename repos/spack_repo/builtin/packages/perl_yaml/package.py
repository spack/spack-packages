# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.perl import PerlPackage

from spack.package import *


class PerlYaml(PerlPackage):
    """This module has been released to CPAN as YAML::Old, and soon YAML.pm
    will be changed to just be a frontend interface module for all the
    various Perl YAML implementation modules, including YAML::Old"""

    homepage = "https://metacpan.org/pod/YAML"
    url = "https://cpan.metacpan.org/authors/id/T/TI/TINITA/YAML-1.27.tar.gz"

    maintainers("robertexternbrink")

    license("GPL-1.0-or-later OR Artistic-1.0-Perl")

    version(
        "1.321",
        sha256="d461167b8b4aa9244f736a7a740830141e61dddee301e456bf642e81d3cea193",
        url="https://cpan.metacpan.org/authors/id/T/TI/TINITA/YAML-1.321.tar.gz",
    )
    # CVE-2026-63676 (unrated).
    version(
        "1.30",
        sha256="5030a6d6cbffaf12583050bf552aa800d4646ca9678c187add649227f57479cd",
        deprecated=True,
    )
    # Predates the security fix published in 1.28 (unrated).
    version(
        "1.27",
        sha256="c992a1e820de0721b62b22521de92cdbf49edc306ab804c485b4b1ec25f682f9",
        deprecated=True,
    )
