# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.perl import PerlPackage

from spack.package import *


class PerlHttpParserXs(PerlPackage):
    """A fast, primitive HTTP request parser"""

    homepage = "https://metacpan.org/pod/HTTP::Parser::XS"
    url = "https://cpan.metacpan.org/authors/id/K/KA/KAZUHO/HTTP-Parser-XS-0.17.tar.gz"

    maintainers("EbiArnie")

    license("Artistic-1.0-Perl OR GPL-1.0-or-later")

    version("0.18", sha256="4a3c409b40ec56b18e23c302339bff2411a66e1ed6a822412f268eb698600afd")
    # CVE-2026-116130
    version(
        "0.17",
        sha256="794e6833e326b10d24369f9cdbfc1667105ef6591e8f41e561a3d41a7027a809",
        deprecated=True,
    )

    depends_on("c", type="build")  # generated

    def setup_build_environment(self, env: EnvironmentModifications) -> None:
        # Makefile.PL loads the bundled inc::Module::Install from the current directory
        env.set("PERL_USE_UNSAFE_INC", "1")
