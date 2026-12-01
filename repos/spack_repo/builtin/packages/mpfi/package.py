# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class Mpfi(AutotoolsPackage):
    """Library for arbitrary precision interval arithmetic based on MPFR"""

    # Notice: no simple way to deduct URL from version
    homepage = "https://perso.ens-lyon.fr/nathalie.revol/software.html"

    maintainers("robertexternbrink")

    license("LGPL-3.0-only")

    version(
        "1.5.5",
        url="https://gitlab.inria.fr/mpfi/mpfi/-/archive/1.5.5/mpfi-1.5.5.tar.gz",
        sha256="47df389d0a529f98fec4c8d400c3f18e1d292c59efd91dd6fcab840da38cc5b9",
    )
    version(
        "1.5.4",
        url="https://gforge.inria.fr/frs/download.php/file/38111/mpfi-1.5.4.tgz",
        sha256="3b3938595d720af17973deaf727cfc0dd41c8b16c20adc103a970f4a43ae3a56",
    )
    version(
        "1.5.3",
        url="https://gforge.inria.fr/frs/download.php/file/37331/mpfi-1.5.3.tar.bz2",
        sha256="2383d457b208c6cd3cf2e66b69c4ce47477b2a0db31fbec0cd4b1ebaa247192f",
    )

    # fix gcc 14+ build (https://gitlab.inria.fr/mpfi/mpfi/-/work_items/21774)
    patch(
        "https://gitlab.inria.fr/mpfi/mpfi/-/commit/a02e3f9cc10767cc4284a2ef6554f6df85e41982.diff",
        sha256="fcd9ddca317682e65019629742e4095fa14181010b7a997055db2fec7f167cd9",
        level=2,
        when="@1.5.4",
    )

    depends_on("autoconf", type="build")
    depends_on("automake", type="build")
    depends_on("automake@1.13:", when="@1.5.5:", type="build")
    depends_on("libtool", type="build")
    depends_on("m4", type="build")
    depends_on("texinfo", type="build")
    depends_on("gmp", type=("build", "link"))
    depends_on("mpfr", type=("build", "link"))
    depends_on("mpfr@4.0.1:", when="@1.5.5:", type=("build", "link"))

    def configure_args(self):
        args = ["--with-gmp=" + self.spec["gmp"].prefix, "--with-mpfr=" + self.spec["mpfr"].prefix]
        return args
