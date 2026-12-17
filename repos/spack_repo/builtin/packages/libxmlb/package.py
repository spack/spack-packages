# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.meson import MesonPackage

from spack.package import *


class Libxmlb(MesonPackage):
    """Create and query binary XML files."""

    homepage = "https://github.com/hughsie/libxmlb"
    url = "https://github.com/hughsie/libxmlb/releases/download/0.3.30/libxmlb-0.3.30.tar.xz"

    license("LGPL-2.1-or-later")

    version("0.3.30", sha256="2cb894b873aac5fc9e9b6228d4e795f7236d16e429ed2de8f95179a131be3a68")

    variant("doc", default=True, description="Build developer documentation with GTK-Doc")

    depends_on("c", type="build")
    depends_on("diffutils", type="build")
    depends_on("gobject-introspection", type="build")
    depends_on("gtk-doc", when="+doc", type="build")
    depends_on("meson@0.58.2:", type="build")
    depends_on("pkgconfig", type="build")
    depends_on("python", type="build")

    depends_on("glib@2.56:")
    depends_on("xz")
    depends_on("zstd")

    def meson_args(self):
        gtkdoc = "true" if self.spec.satisfies("+doc") else "false"
        return [
            f"-Dgtkdoc={gtkdoc}",
            f"-Dtests={str(self.run_tests).lower()}",
            "-Dlzma=enabled",
            "-Dzstd=enabled",
        ]
