# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.makefile import MakefilePackage

from spack.package import *


class Openlibm(MakefilePackage):
    """OpenLibm is an effort to have a high quality, portable, standalone C
    mathematical library"""

    homepage = "https://github.com/JuliaMath/openlibm"
    url = "https://github.com/JuliaMath/openlibm/archive/refs/tags/v0.8.0.tar.gz"

    maintainers("haampie")

    license("MIT AND BSD-2-Clause AND ISC AND LGPL-2.1-or-later")

    version("0.8.8", sha256="721bab18ff37160fd9e903eb211ff26fdee38c3d0041d556b07d76089c435d17")
    version("0.8.7", sha256="e328a1d59b94748b111e022bca6a9d2fc0481fb57d23c87d90f394b559d4f062")
    version("0.8.6", sha256="347998968cfeb2f9b91de6a8e85d2ba92dec0915d53500a4bc483e056f85b94c")
    version("0.8.5", sha256="d380c2d871f6dc16e22893569d57bda9121742cc8f6534510526e5278867c6cf")
    version("0.8.4", sha256="c0bac12a6596f2315341790a7f386f9162a5b1f98db9ec40d883fce64e231942")
    version("0.8.3", sha256="9f83e40d1180799e580371691be522f245da4c2fdae3f09cd33031706de4c59c")
    version("0.8.2", sha256="7244f9aa468584744e260cef740d57d10eab6e9c05f62084f8f2ba457f4b4b1d")
    version("0.8.1", sha256="ba8a282ecd92d0033f5656bb20dfc6ea3fb83f90ba69291ac8f7beba42dcffcf")
    version("0.8.0", sha256="03620768df4ca526a63dd675c6de95a5c9d167ff59555ce57a61c6bf49e400ee")
    version("0.7.5", sha256="be983b9e1e40e696e8bbb7eb8f6376d3ca0ae675ae6d82936540385b0eeec15b")

    depends_on("c", type="build")  # generated
    depends_on("cxx", type="build")  # generated

    def _make_args(self, prefix):
        use_clang = self.spec.satisfies("%c=llvm") or self.spec.satisfies("%c=apple-clang")
        return [
            f"prefix={prefix}",
            f"CC={spack_cc}",
            "USEGCC={0}".format("1" if self.spec.satisfies("%c=gcc") else "0"),
            "USECLANG={0}".format("1" if use_clang else "0"),
        ]

    def build(self, spec, prefix):
        make(*self._make_args(prefix))

    def install(self, spec, prefix):
        make("install", *self._make_args(prefix))
