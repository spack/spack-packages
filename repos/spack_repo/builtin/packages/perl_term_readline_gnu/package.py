# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)
from spack_repo.builtin.build_systems.perl import PerlPackage

from spack.package import *


class PerlTermReadlineGnu(PerlPackage):
    """Perl extension for the GNU Readline/History Library."""

    homepage = "https://metacpan.org/pod/Term::ReadLine::Gnu"
    url = "https://cpan.metacpan.org/authors/id/H/HA/HAYASHI/Term-ReadLine-Gnu-1.36.tar.gz"

    maintainers("robertexternbrink")

    license("GPL-1.0-or-later OR Artistic-1.0-Perl")

    version(
        "1.47",
        sha256="3b07ac8a9b494c50aa87a40dccab3f879b92eb9527ac0f2ded5d4743d166b649",
        url="https://cpan.metacpan.org/authors/id/H/HA/HAYASHI/Term-ReadLine-Gnu-1.47.tar.gz",
    )
    version("1.46", sha256="b13832132e50366c34feac12ce82837c0a9db34ca530ae5d27db97cf9c964c7b")
    version("1.36", sha256="9a08f7a4013c9b865541c10dbba1210779eb9128b961250b746d26702bab6925")

    depends_on("readline")
    depends_on("ncurses", when="@1.38:")

    depends_on("c", type="build")

    @run_before("configure", when="@1.38:")
    def use_spack_compiler_for_probes(self):
        filter_file("$Config{cc}", "$ENV{CC}", "Makefile.PL", string=True)

    def configure_args(self):
        if self.spec.satisfies("@:1.37"):
            return []

        readline = self.spec["readline"]
        libraries = readline.libs + self.spec["ncurses"].libs
        return [
            f"--includedir={readline.prefix.include}",
            f"--libdir={':'.join(libraries.directories)}",
            f"CC={spack_cc}",
            f"LD={spack_cc}",
        ]
