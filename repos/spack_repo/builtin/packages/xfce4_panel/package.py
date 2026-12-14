# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class Xfce4Panel(AutotoolsPackage):
    """Panel manager for Xfce4"""

    homepage = "https://docs.xfce.org/xfce/xfce4-panel/start"
    list_url = "https://archive.xfce.org/src/xfce/xfce4-panel/"
    list_depth = 1

    maintainers("teaguesterling")

    license("GPLv2 OR LGPLv2", checked_by="teaguesterling")  # https://wiki.xfce.org/licenses/audit

    version("4.20.9", sha256="eb73df143602e8694c40b75bf7161427803d417b15e7503d894b6370c71b0421")
    version("4.18.0", sha256="be80023fd546587831bab25ded15ae4c9e346289a75744b6ba4cf4ee53794710")
    version("4.16.0", sha256="5e979aeeb37d306d72858b1bc67448222ea7a68de01409055b846cd31f3cc53d")

    variant("introspection", default=True, description="Build with gobject-introspection support")
    variant(
        "notification",
        default=True,
        description="Build with startup-notification support",
        when="@:4.18",
    )

    patch("fix-libxfce4util-gir.patch", when="@4.16.0")  # Capitalization difference causes error

    # Base requirements
    depends_on("c", type="build")
    depends_on("intltool@0.51.0:", when="@:4.18", type="build")
    with when("@4.20:"):
        depends_on("pkgconfig", type="build")
        depends_on("gettext@0.19.8:", type=("build", "link"))

    with default_args(type=("build", "link", "run")):
        depends_on("libxfce4ui")
        depends_on("libxfce4util")
        depends_on("exo")
        depends_on("garcon")
        depends_on("libwnck@3:")
        depends_on("glib@2:")
        depends_on("gtkplus@3:")
        depends_on("startup-notification", when="@:4.18 +notification")
        with when("+introspection"):
            depends_on("libxfce4ui+introspection")
        with when("@4.20:"):
            depends_on("cairo@1.16:")
            depends_on("exo@4.18:")
            depends_on("garcon@4.18:")
            depends_on("glib@2.72:")
            depends_on("libx11@1.6.7:")
            depends_on("libxext@1.0:")
            depends_on("libxfce4ui@4.18:")
            depends_on("libxfce4util@4.18:")
            depends_on("libxfce4windowing@4.20.6:")
            depends_on("xfconf@4.18:")
            depends_on("gobject-introspection@1.72:", when="+introspection")
            depends_on("libxfce4util+introspection", when="+introspection")
        with when("@4.18.0:"):
            depends_on("glib@2.66:")
            depends_on("gtkplus@3.24:")
            depends_on("gobject-introspection@1.66:", when="+introspection")
        with when("@4.16.0:"):
            depends_on("glib@2.50:")
            depends_on("gtkplus@3.22:")
            depends_on("gobject-introspection@1.60:", when="+introspection")

    def url_for_version(self, version):
        return f"{self.list_url}{version.up_to(2)}/{self.name}-{version}.tar.bz2"

    def configure_args(self):
        args = self.enable_or_disable("introspection")
        if self.spec.satisfies("@4.20:"):
            args.extend(["--enable-x11", "--disable-wayland", "--disable-gtk-doc"])
        return args
