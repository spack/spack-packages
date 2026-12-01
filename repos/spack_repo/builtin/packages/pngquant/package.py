# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage
from spack_repo.builtin.build_systems.cargo import CargoPackage

from spack.package import *


class Pngquant(CargoPackage, AutotoolsPackage):
    """
    pngquant is a command-line utility and a library for lossy compression of
    PNG images.
    """

    homepage = "https://pngquant.org/"
    url = "https://pngquant.org/pngquant-2.12.5-src.tar.gz"

    maintainers("robertexternbrink")

    license("GPL-3.0-or-later")

    version(
        "3.0.3",
        sha256="68a12bdd8825f9989f4ee9a6ab0b42727dae57728b939ef63453366697a07232",
        url="https://static.crates.io/crates/pngquant/pngquant-3.0.3.crate",
        extension="tar.gz",
    )
    version("2.12.5", sha256="3638936cf6270eeeaabcee42e10768d78e4dc07cac9310307835c1f58b140808")

    build_system("cargo", "autotools", default="cargo")
    requires("build_system=cargo", when="@3:")
    requires("build_system=autotools", when="@:2")

    depends_on("c", type="build")
    depends_on("rust@1.63:", when="@3:", type="build")
    depends_on("pkgconfig", when="@3:", type="build")
    depends_on("libpng")
    depends_on("lcms", when="@3:")
    depends_on("zlib-api", when="@3:")

    @property
    def build_args(self):
        return ["--locked"]
