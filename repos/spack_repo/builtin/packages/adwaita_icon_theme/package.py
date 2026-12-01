# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage
from spack_repo.builtin.build_systems.meson import MesonPackage

from spack.package import *


class AdwaitaIconTheme(MesonPackage, AutotoolsPackage):
    """Mostly private use system icons."""

    homepage = "https://gitlab.gnome.org/GNOME/adwaita-icon-theme"
    url = "https://ftp.gnome.org/pub/gnome/sources/adwaita-icon-theme/3.38/adwaita-icon-theme-3.38.0.tar.xz"

    maintainers("robertexternbrink")

    license("LGPL-3.0-or-later OR CC-BY-SA-3.0")

    version(
        "51.0",
        sha256="ba561cf3c96305a47179fa5605856ad695c9238ea07f7093aebd9ba80c4e323b",
        url="https://download.gnome.org/sources/adwaita-icon-theme/51/adwaita-icon-theme-51.0.tar.xz",
    )
    version("3.38.0", sha256="6683a1aaf2430ccd9ea638dd4bfe1002bc92b412050c3dba20e480f979faaf97")

    build_system(
        conditional("meson", when="@51:"),
        conditional("autotools", when="@:3.38"),
        default="meson",
    )

    depends_on("meson@0.64:", type="build", when="build_system=meson")
    depends_on("gtkplus@3:", type="build", when="build_system=meson")
    depends_on("gdk-pixbuf", type="build", when="build_system=autotools")
    depends_on("librsvg", type="build", when="build_system=autotools")

    def setup_dependent_build_environment(
        self, env: EnvironmentModifications, dependent_spec: Spec
    ) -> None:
        env.prepend_path("XDG_DATA_DIRS", self.prefix.share)

    def setup_dependent_run_environment(
        self, env: EnvironmentModifications, dependent_spec: Spec
    ) -> None:
        env.prepend_path("XDG_DATA_DIRS", self.prefix.share)

    def setup_build_environment(self, env: EnvironmentModifications) -> None:
        env.prepend_path("XDG_DATA_DIRS", self.prefix.share)

    def setup_run_environment(self, env: EnvironmentModifications) -> None:
        env.prepend_path("XDG_DATA_DIRS", self.prefix.share)
