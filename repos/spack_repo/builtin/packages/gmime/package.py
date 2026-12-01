# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class Gmime(AutotoolsPackage):
    """GMime is a C/C++ library which may be used for the creation and
    parsing of messages using the Multipurpose Internet Mail Extension (MIME).
    """

    homepage = "https://github.com/jstedfast/gmime"
    url = "https://download.gnome.org/sources/gmime/2.6/gmime-2.6.23.tar.xz"

    maintainers("robertexternbrink")

    license("LGPL-2.1-or-later")

    version(
        "3.2.15",
        sha256="84cd2a481a27970ec39b5c95f72db026722904a2ccf3fdbd57b280cf2d02b5c4",
        url="https://github.com/jstedfast/gmime/releases/download/3.2.15/gmime-3.2.15.tar.xz",
    )
    version("2.6.23", sha256="7149686a71ca42a1390869b6074815106b061aaeaaa8f2ef8c12c191d9a79f6a")

    depends_on("c", type="build")  # generated

    depends_on("glib@2.18.0:")
    depends_on("glib@2.68:", when="@3.2.15:")
    depends_on("libgpg-error")
    depends_on("diffutils", when="@3.2.15:", type="build")
    depends_on("pkgconfig", when="@3.2.15:", type="build")
    depends_on("iconv", when="@3.2.15:")
    depends_on("zlib-api", when="@3.2.15:")
    depends_on("gpgme@1.6:", when="@3.2.15:")
    depends_on("libidn2@2.0:", when="@3.2.15:")

    def configure_args(self):
        if self.spec.satisfies("@3.2.15:") and self.spec["iconv"].name == "libiconv":
            return ["--with-libiconv=gnu"]
        return []
