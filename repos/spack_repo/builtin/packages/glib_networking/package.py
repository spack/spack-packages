# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.meson import MesonPackage

from spack.package import *


class GlibNetworking(MesonPackage):
    """Network-related giomodules for glib."""

    homepage = "https://gitlab.gnome.org/GNOME/glib-networking"
    url = "https://github.com/GNOME/glib-networking/archive/2.66.0.tar.gz"

    maintainers("robertexternbrink")

    license("LGPL-2.0-or-later")

    version(
        "2.90.1",
        sha256="ea95636590098355a05e3027579dba1a9a950b05e456b2488ea03d82e4b6c18a",
        url="https://download.gnome.org/sources/glib-networking/2.90/glib-networking-2.90.1.tar.xz",
    )
    version("2.66.0", sha256="186a670c00525d62aa160bc3e492d9efd2f59c540c50477982eb732ed62ee96c")
    version("2.65.90", sha256="91b35c5d7472d10229b0b01c0631ac171903e96f84a6fb22c4126a40528c09e2")
    version("2.65.1", sha256="d06311004f7dda4561c210f286a3678b631fb7187cb3b90616c5ba39307cc91f")

    depends_on("c", type="build")

    depends_on("gettext", type="build")
    depends_on("pkgconfig", type="build")
    depends_on("glib")
    depends_on("gnutls")
    depends_on("gsettings-desktop-schemas")
    depends_on("libproxy")

    with when("@2.74:"):
        depends_on("meson@0.60:", type="build")
        depends_on("glib@2.73.3:")
        depends_on("gnutls@3.7.4:")
        depends_on("libproxy@0.4.16:")
