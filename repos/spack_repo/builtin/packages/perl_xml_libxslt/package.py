# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)
import os

from spack_repo.builtin.build_systems.perl import PerlPackage

from spack.package import *


class PerlXmlLibxslt(PerlPackage):
    """Interface to the GNOME libxslt library."""

    homepage = "https://metacpan.org/pod/XML::LibXSLT"
    url = "https://cpan.metacpan.org/authors/id/S/SH/SHLOMIF/XML-LibXSLT-1.96.tar.gz"

    maintainers("robertexternbrink")

    license("GPL-1.0-or-later OR Artistic-1.0-Perl")

    version("2.003000", sha256="7caa5aee72f53be59d8b84eecb6864a07c612a12ea6b27d5c706960edcd54587")
    version("2.002001", sha256="df8927c4ff1949f62580d1c1e6f00f0cd56b53d3a957ee4b171b59bffa63b2c0")
    version("1.96", sha256="2a5e374edaa2e9f9d26b432265bfea9b4bb7a94c9fbfef9047b298fce844d473")

    depends_on("c", type="build")  # generated

    depends_on("pkgconfig", type="build", when="@1.98:")
    depends_on("libxslt")
    depends_on("perl-xml-libxml")

    def configure_args(self):
        if self.spec.satisfies("@2.003000: platform=linux"):
            # Makefile.PL builds and loads an XS probe. Use Spack's wrapper so
            # the probe and the installed module can resolve their libraries.
            cc = os.environ["CC"]
            return [f"CC={cc}", f"LD={cc}"]
        return []
