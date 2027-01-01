# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class Libxfce4windowing(AutotoolsPackage):
    """Windowing system abstraction library for Xfce."""

    homepage = "https://docs.xfce.org/xfce/libxfce4windowing/start"
    # fmt: off
    url = "https://archive.xfce.org/src/xfce/libxfce4windowing/4.20/libxfce4windowing-4.20.7.tar.bz2"
    # fmt: on

    license("LGPL-2.1-or-later")

    version("4.20.7", sha256="01320b279648ab5b13263f8d260bc5958be599e1eaac77c4503598dfcf96c8bb")

    with default_args(type="build"):
        depends_on("c")
        depends_on("pkgconfig")
        depends_on("python@3:")

    depends_on("gettext", type=("build", "link"))
    depends_on("glib@2.72:", type=("build", "link", "run"))
    depends_on("gtkplus@3.24.10:")
    depends_on("gdk-pixbuf@2.42.8:")
    depends_on("libx11@1.6.7:")
    depends_on("libwnck@3.14:")
    depends_on("libdisplay-info@0.1.1:")
    depends_on("libxrandr@1.5:")

    def configure_args(self):
        return [
            "--enable-x11",
            "--disable-wayland",
            "--disable-introspection",
            "--disable-gtk-doc",
        ]
