# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.autotools import AutotoolsPackage
from spack_repo.builtin.build_systems.meson import MesonPackage

from spack.package import *


class HicolorIconTheme(AutotoolsPackage, MesonPackage):
    """icon-theme contains the standard also references the default
    icon theme called hicolor."""

    homepage = "https://www.freedesktop.org/wiki/Software/icon-theme/"
    url = "https://icon-theme.freedesktop.org/releases/hicolor-icon-theme-0.17.tar.xz"

    maintainers("robertexternbrink")

    license("GPL-2.0-only")

    build_system(
        conditional("autotools", when="@:0.17"),
        conditional("meson", when="@0.18:"),
        default="meson",
    )

    version("0.18", sha256="db0e50a80aa3bf64bb45cbca5cf9f75efd9348cf2ac690b907435238c3cf81d7")
    version("0.17", sha256="317484352271d18cbbcfac3868eab798d67fff1b8402e740baa6ff41d588a9d8")

    depends_on("meson@0.60:", type="build", when="build_system=meson")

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
