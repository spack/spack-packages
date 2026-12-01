# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage
from spack_repo.builtin.build_systems.meson import MesonPackage

from spack.package import *


class Cairomm(MesonPackage, AutotoolsPackage):
    """Cairomm is a C++ wrapper for the cairo graphics library."""

    homepage = "https://www.cairographics.org/cairomm/"
    url = "https://cairographics.org/releases/cairomm-1.6.4.tar.gz"

    maintainers("robertexternbrink")

    license("LGPL-2.0-or-later AND MPL-1.1")

    build_system(
        conditional("meson", when="@1.18:"),
        conditional("autotools", when="@:1.17"),
        default="meson",
    )

    version(
        "1.18.1",
        sha256="e0e996a979ee52c840dca3ee74f5d005e3259b94ddce58f255d3b6f47c8cb41d",
        url="https://cairographics.org/releases/cairomm-1.18.1.tar.xz",
    )
    version("1.6.4", sha256="3cb2c898d0ceb94ad2deb722b50a3a6ee46abdda741ecd6e5a40517c85ecea4c")
    version("1.6.2", sha256="068edc1743d92ff1d102141ba7597ba02a47379f9cb97799b0c3310848b56eff")

    depends_on("cxx", type="build")  # generated
    depends_on("meson@0.62:", type="build", when="build_system=meson")

    depends_on("cairo")
    depends_on("cairo@1.14:", when="build_system=meson")
    depends_on("libsigcpp", when="build_system=autotools")
    depends_on("sigcpp@3:", when="build_system=meson")
    depends_on("pkgconfig", type="build")
