# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.perl import PerlPackage

from spack.package import *


class PerlModuleRuntime(PerlPackage):
    """Runtime module handling"""

    homepage = "https://metacpan.org/pod/Module::Runtime"
    url = "http://search.cpan.org/CPAN/authors/id/Z/ZE/ZEFRAM/Module-Runtime-0.016.tar.gz"

    maintainers("robertexternbrink")

    license("GPL-1.0-or-later OR Artistic-1.0-Perl")

    version(
        "0.018",
        sha256="0bf77ef68e53721914ff554eada20973596310b4e2cf1401fc958601807de577",
        url="https://cpan.metacpan.org/authors/id/H/HA/HAARG/Module-Runtime-0.018.tar.gz",
    )
    version("0.016", sha256="68302ec646833547d410be28e09676db75006f4aa58a11f3bdb44ffe99f0f024")

    depends_on("perl-module-build", type="build", when="@:0.016")
