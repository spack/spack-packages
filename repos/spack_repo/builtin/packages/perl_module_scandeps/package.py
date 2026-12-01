# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.perl import PerlPackage

from spack.package import *


class PerlModuleScandeps(PerlPackage):
    """Module::ScanDeps - Recursively scan Perl code for dependencies"""

    homepage = "https://metacpan.org/pod/Module::ScanDeps"
    url = "https://cpan.metacpan.org/authors/id/R/RS/RSCHUPP/Module-ScanDeps-1.31.tar.gz"

    maintainers("robertexternbrink")

    license("GPL-1.0-or-later OR Artistic-1.0-Perl")

    version(
        "1.37",
        sha256="1f5e119cade1466c39c71e5bc35a8d4f4e672635db03d79a5a0dcf08c4e2b5a3",
        url="https://cpan.metacpan.org/authors/id/R/RS/RSCHUPP/Module-ScanDeps-1.37.tar.gz",
    )
    version(
        "1.31",
        sha256="fc4d98d2b0015745f3b55b51ddf4445a73b069ad0cb7ec36d8ea781d61074d9d",
        deprecated=True,
    )

    depends_on("perl-test-requires", type="test")
    depends_on("perl-ipc-run3@0.048:", when="@1.34:", type="test")
