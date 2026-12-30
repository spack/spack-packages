# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.perl import PerlPackage

from spack.package import *


class PerlBKeywords(PerlPackage):
    """Lists of reserved barewords and symbol names"""

    homepage = "https://metacpan.org/pod/B::Keywords"
    url = "https://cpan.metacpan.org/authors/id/R/RU/RURBAN/B-Keywords-1.26.tar.gz"

    maintainers("EbiArnie")

    version("1.30", sha256="f40bf9b1719854ee97eada2ba81a2603a5c9c9a17066492585f3686f7ce8cf7f")
    version("1.26", sha256="2daa155d2f267fb0dedd87f8a4c4fb5663879fc106517b1ee258353ef87aed34")
