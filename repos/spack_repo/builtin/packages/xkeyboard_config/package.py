# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage
from spack_repo.builtin.build_systems.meson import MesonPackage
from spack_repo.builtin.build_systems.xorg import XorgPackage

from spack.package import *


class XkeyboardConfig(AutotoolsPackage, MesonPackage, XorgPackage):
    """This project provides a consistent, well-structured, frequently
    released, open source database of keyboard configuration data. The
    project is targeted to XKB-based systems."""

    homepage = "https://www.freedesktop.org/wiki/Software/XKeyboardConfig/"

    maintainers("robertexternbrink")

    xorg_mirror_path = "data/xkeyboard-config/xkeyboard-config-2.18.tar.gz"

    license("MIT")

    version(
        "2.49",
        sha256="deda99f75a41532db85661cac01793c9b48b5e68a78ecd259fe8b3a7d8fddd61",
        url="https://gitlab.freedesktop.org/xkeyboard-config/xkeyboard-config/-/archive/xkeyboard-config-2.49/xkeyboard-config-xkeyboard-config-2.49.tar.gz",
    )
    version("2.34", sha256="a5882238b4199ca90428aea102790aaa847e6e214653d956bf2abba3027107ba")
    version("2.18", sha256="d5c511319a3bd89dc40622a33b51ba41a2c2caad33ee2bfe502363fcc4c3817d")

    build_system(
        conditional("autotools", when="@:2.34"),
        conditional("meson", when="@2.35:"),
        default="meson",
    )

    with when("build_system=autotools"):
        depends_on("c", type="build")
        depends_on("libx11@1.4.3:")
        depends_on("intltool@0.30:", type="build")
        depends_on("xproto@7.0.20:", type="build")

    with when("build_system=meson"):
        depends_on("gettext", type="build")
        depends_on("meson@0.54:", type="build")
        depends_on("meson@0.56:", when="@2.42:", type="build")
        depends_on("meson@0.61:", when="@2.45:", type="build")
        depends_on("perl", type="build")
        depends_on("python@3.11:", when="@2.48:", type="build")

    depends_on("libxslt", type="build")
    depends_on("pkgconfig", type="build")

    provides("xkbdata-api")

    # TODO: missing dependencies
    # xgettext
    # msgmerge
    # msgfmt
    # gmsgfmt
    # perl@5.8.1:
    # perl XML::Parser

    def setup_dependent_build_environment(
        self, env: EnvironmentModifications, dependent_spec: Spec
    ) -> None:
        env.prepend_path("XKB_CONFIG_ROOT", self.prefix.share.X11.xkb)

    def setup_dependent_run_environment(
        self, env: EnvironmentModifications, dependent_spec: Spec
    ) -> None:
        env.prepend_path("XKB_CONFIG_ROOT", self.prefix.share.X11.xkb)
