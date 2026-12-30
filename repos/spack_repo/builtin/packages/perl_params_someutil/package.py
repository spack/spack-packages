# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.perl import PerlPackage

from spack.package import *


class PerlParamsSomeutil(PerlPackage):
    """Utilities for checking parameter and data types."""

    homepage = "https://metacpan.org/pod/Params::SomeUtil"
    url = "https://cpan.metacpan.org/authors/id/P/PL/PLICEASE/Params-SomeUtil-1.12.tar.gz"

    license("Artistic-1.0-Perl OR GPL-1.0-or-later")

    version("1.12", sha256="ca61027a5c7f9ce2e31285c67a0bdc4f052c62051adfb7406d79ea0f23e5c1f0")

    depends_on("c", type="build")
