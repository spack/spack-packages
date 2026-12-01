# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage
from spack_repo.builtin.build_systems.meson import MesonBuilder, MesonPackage

from spack.package import *


class Libsecret(MesonPackage, AutotoolsPackage):
    """libsecret is a library for storing and retrieving passwords and other
    secrets. It communicates with the "Secret Service" using D-Bus.
    gnome-keyring and ksecretservice are both implementations of a Secret
    Service.

    libsecret replaces libgnome-keyring
    """

    homepage = "https://wiki.gnome.org/Projects/Libsecret"
    url = "http://ftp.gnome.org/pub/gnome/sources/libsecret/0.18/libsecret-0.18.8.tar.xz"

    maintainers("robertexternbrink")

    license("LGPL-2.1-or-later")

    version(
        "0.21.8.2",
        sha256="142948339c5b971d8f6a8c7099521f6fd319b6fe73d2694b4e6d3310ed28b6e6",
        url="https://download.gnome.org/sources/libsecret/0.21/libsecret-0.21.8.2.tar.xz",
    )
    version("0.18.8", sha256="3bfa889d260e0dbabcf5b9967f2aae12edcd2ddc9adc365de7a5cc840c311d15")

    build_system(
        conditional("meson", when="@0.21:"),
        conditional("autotools", when="@:0.18"),
        default="meson",
    )

    variant("gcrypt", default=True, description="Build with libgcrypt")
    variant("gobj", default=False, description="Build with gobject-introspection")
    # Optional Vala support is not implemented yet
    # variant('vala', default=False, descript='Build with Vala support')

    depends_on("c", type="build")  # generated

    depends_on("pkgconfig", type="build")
    depends_on("meson@0.50:", type="build", when="build_system=meson")
    depends_on("gettext", type="build", when="build_system=meson")
    depends_on("dbus", type="test", when="build_system=meson")
    #    depends_on('mesa')
    # https://gitlab.gnome.org/GNOME/libsecret/blob/master/meson.build
    depends_on("glib@2.44:")
    depends_on("libgcrypt@1.2.2:", when="+gcrypt")
    depends_on("gobject-introspection", when="+gobj")
    # depends_on('vala', when='+vala') # Package doesn't exist yet

    def url_for_version(self, version):
        url = "http://ftp.gnome.org/pub/gnome/sources/libsecret"
        return url + "/%s/libsecret-%s.tar.xz" % (version.up_to(2), version)

    # https://www.linuxfromscratch.org/blfs/view/svn/gnome/libsecret.html
    def configure_args(self):
        args = []
        args.append("--disable-static")
        args.append("--disable-manpages")
        if "+gcrypt" not in self.spec:
            args.append("--disable-gcrypt")
        return args


class MesonBuilder(MesonBuilder):
    def meson_args(self):
        crypto = "libgcrypt" if self.spec.satisfies("+gcrypt") else "disabled"
        introspection = "true" if self.spec.satisfies("+gobj") else "false"
        return [
            f"-Dcrypto={crypto}",
            f"-Dintrospection={introspection}",
            "-Dgtk_doc=false",
            "-Dmanpage=false",
            "-Dvapi=false",
        ]
