# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.perl import PerlPackage

from spack.package import *


class PerlLogAny(PerlPackage):
    """Bringing loggers and listeners together"""

    homepage = "https://metacpan.org/pod/Log::Any"
    url = "https://cpan.metacpan.org/authors/id/P/PR/PREACTION/Log-Any-1.717.tar.gz"

    maintainers("EbiArnie")

    license("GPL-1.0-or-later OR Artistic-1.0-Perl")

    version("1.720", sha256="1fa8a6121dce297406f67adbcb4d92db01e9dd85781cb6ef710dc333bb9cfd56")
    version("1.717", sha256="56649da0f3900230c9e3d29252cb0a74806fb2ddebd22805acd7368959a65bca")
