# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.perl import PerlPackage

from spack.package import *


class PerlInlineC(PerlPackage):
    """C Language Support for Inline"""

    homepage = "https://metacpan.org/pod/Inline::C"
    url = "http://search.cpan.org/CPAN/authors/id/T/TI/TINITA/Inline-C-0.78.tar.gz"

    maintainers("robertexternbrink")

    license("GPL-1.0-or-later OR Artistic-1.0-Perl")

    version(
        "0.82",
        sha256="10fbcf1e158d1c8d77e1dd934e379165b126a45c13645ad0be9dc07d151dd0cc",
        url="https://cpan.metacpan.org/authors/id/E/ET/ETJ/Inline-C-0.82.tar.gz",
    )
    version("0.81", sha256="f185258d9050d7f79b4f00f12625cc469c2f700ff62d3e831cb18d80d2c87aac")
    version("0.78", sha256="9a7804d85c01a386073d2176582b0262b6374c5c0341049da3ef84c6f53efbc7")

    depends_on("perl-yaml-libyaml", type=("build", "run"))
    depends_on("perl-parse-recdescent", type=("build", "run"))
    depends_on("perl-inline", type=("build", "run"))
    depends_on("perl-inline@0.86:", when="@0.82:", type=("build", "run"))
    depends_on("perl-pegex", type=("build", "run"))
    depends_on("perl-file-copy-recursive", type=("build", "run"))
