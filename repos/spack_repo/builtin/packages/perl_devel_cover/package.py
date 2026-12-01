# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.perl import PerlPackage

from spack.package import *


class PerlDevelCover(PerlPackage):
    """Devel::Cover - Perl extension for code coverage metrics"""

    homepage = "https://metacpan.org/pod/Devel::Cover"
    url = "https://cpan.metacpan.org/authors/id/P/PJ/PJCJ/Devel-Cover-1.40.tar.gz"

    maintainers("robertexternbrink")

    license("GPL-1.0-or-later OR Artistic-1.0-Perl")

    version("1.52", sha256="9d90b44ab602ca373fa221255708de4d19df86026f4d7110bef608846eed44fb")
    version("1.42", sha256="cb9c45dee359f3d259856450389df270e2ecea1b49f5f8800fdb972ff50bbebb")
    version("1.40", sha256="26e2f431fbcf7bff3851f352f83b84067c09ff206f40ab975cad8d2bafe711a8")

    depends_on("c", type="build")
    depends_on("perl@5.20:", when="@1.52:", type=("build", "link", "run", "test"))
    depends_on("perl-html-parser@3.72:", type=("build", "run"))
