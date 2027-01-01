# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.perl import PerlPackage

from spack.package import *


class PerlYamlPp(PerlPackage):
    """YAML 1.2 processor written in Perl."""

    homepage = "https://metacpan.org/pod/YAML::PP"
    url = "https://cpan.metacpan.org/authors/id/T/TI/TINITA/YAML-PP-v0.43.0.tar.gz"

    license("Artistic-1.0-Perl OR GPL-1.0-or-later")

    version("0.43.0", sha256="f4a2a6d22b32a31e418debcbd04b843ba0997f9dea0fcc1f96b08b2f2ebcb2e7")

    depends_on("perl@5.8.0:", type=("build", "link", "run", "test"))
    depends_on("perl-test-warnings@0.005:", type="test")
