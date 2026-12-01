# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.perl import PerlPackage

from spack.package import *


class PerlYamlLibyaml(PerlPackage):
    """Perl YAML Serialization using XS and libyaml"""

    homepage = "https://metacpan.org/pod/YAML::LibYAML"
    url = "http://search.cpan.org/CPAN/authors/id/T/TI/TINITA/YAML-LibYAML-0.67.tar.gz"

    maintainers("robertexternbrink")

    license("GPL-1.0-or-later OR Artistic-1.0-Perl")

    version(
        "0.910.0",
        sha256="04310e9840b918383a5b9ae9ca4b3bde1b2771ec786c758bd2fffd79d409332b",
        url="https://cpan.metacpan.org/authors/id/T/TI/TINITA/YAML-LibYAML-v0.910.0.tar.gz",
    )
    # CVE-2025-40908 (critical) affects releases before 0.903.0.
    with default_args(deprecated=True):
        version("0.89", sha256="155ab83675345c50add03311acf9dd915955707f909a2abd8b17d7792859b2ec")
        version("0.84", sha256="225bcb39be2d5e3d02df7888d5f99fd8712f048ba539b09232ca1481e70bfd05")
        version("0.67", sha256="e65a22abc912a46a10abddf3b88d806757f44f164ab3167c8f0ff6aa30648187")

    depends_on("c", type="build")  # generated
    depends_on("perl-test-warnings", when="@0.907.0:", type="test")
