# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.perl import PerlPackage

from spack.package import *


class PerlYamlSyck(PerlPackage):
    """Fast, lightweight YAML loader and dumper"""

    homepage = "https://metacpan.org/pod/YAML::Syck"
    url = "https://cpan.metacpan.org/authors/id/T/TO/TODDR/YAML-Syck-1.34.tar.gz"

    maintainers("EbiArnie")

    license("MIT")

    version(
        "1.47",
        sha256="672196ca1c021e3c68f4b5f7b4aec305ad471bbbf448c53c7e40034d6ebb7e1d",
        url="https://cpan.metacpan.org/authors/id/T/TO/TODDR/YAML-Syck-1.47.tar.gz",
    )
    # CVE-2026-57075 and CVE-2026-4177 (critical).
    version(
        "1.34",
        sha256="cc9156ccaebda798ebfe2f31b619e806577f860ed1704262f17ffad3c6e34159",
        deprecated=True,
    )

    depends_on("c", type="build")  # generated

    depends_on("perl@5.6.0:", type=("build", "link", "run", "test"))
