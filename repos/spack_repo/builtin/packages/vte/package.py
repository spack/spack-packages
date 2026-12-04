# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.meson import MesonPackage

from spack.package import *


class Vte(MesonPackage):
    """Virtual Terminal Emulator widget for GTK."""

    homepage = "https://gitlab.gnome.org/GNOME/vte"
    url = "https://download.gnome.org/sources/vte/0.74/vte-0.74.2.tar.xz"

    license("LGPL-3.0-or-later", checked_by="wspear")

    version("0.74.2", sha256="a535fb2a98fea8a2449cd1a02cccf5190131dddff52e715afdace3feb536eae7")
    version("0.74.1", sha256="2328c3f1c998350a18e0e513348e9fc581d57ea4e7b89aedf11e0e3c65042b4f")
    version("0.74.0", sha256="9ae08f777952ba793221152d360550451580f42d3b570e3341ebb6841984c76b")

    variant("gnutls", default=True, description="Enable scrollback encryption via GnuTLS")

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("pkgconfig", type="build")
    depends_on("glib@2.72:")
    depends_on("gtkplus@3.24:3")
    depends_on("pango")
    depends_on("pcre2")
    depends_on("icu4c")
    depends_on("fribidi")
    depends_on("zlib-api")
    depends_on("gnutls", when="+gnutls")

    def url_for_version(self, version):
        return f"https://download.gnome.org/sources/vte/{version.up_to(2)}/vte-{version}.tar.xz"
      
    def meson_args(self):
        return [
            "-Dgtk3=true",
            "-Dgtk4=false",
            "-Dgir=false",
            "-Dvapi=false",
            "-Ddocs=false",
            "-D_systemd=false",
            f"-Dgnutls={'true' if self.spec.satisfies('+gnutls') else 'false'}",
        ]
