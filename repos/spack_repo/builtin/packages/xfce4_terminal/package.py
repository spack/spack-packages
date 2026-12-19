# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class Xfce4Terminal(AutotoolsPackage):
    """Modern terminal emulator for the Xfce desktop environment."""

    homepage = "https://docs.xfce.org/apps/terminal/start"
    url = "https://archive.xfce.org/src/apps/xfce4-terminal/1.1/xfce4-terminal-1.1.4.tar.bz2"

    license("GPL-2.0-or-later", checked_by="wspear")

    version("1.1.4", sha256="873c921da1f4b986ffb459d4960789c9c063af98648c9f0ca146dc6f6f5b71b7")
    version("1.1.3", sha256="214dd588d441b69f816009682a3bb4652cc19bed7ea64b612a12f097417b3d45")
    version("1.1.2", sha256="79a85ee216502c7248e04d560adf8fef86b9d0e047f81e9ea4fe26fbda34d810")
    version("1.1.1", sha256="5ab5c9b49c00be29f0be4eee5ccfa5073b16f2456185270265a9324549080aa6")
    version("1.1.0", sha256="40823377242b9b09749f5d4a550f41d465153c235c31f34052f804d3453ad4a3")

    depends_on("c", type="build")
    depends_on("pkgconfig", type="build")
    depends_on("gettext", type="build")
    depends_on("glib@2.50:")
    depends_on("gtkplus@3.22:3")
    depends_on("libxfce4ui@4.16:")
    depends_on("xfconf@4.16:")
    depends_on("vte@0.51:")
    depends_on("pcre2")

    def url_for_version(self, version):
        return (
            f"https://archive.xfce.org/src/apps/xfce4-terminal/"
            f"{version.up_to(2)}/xfce4-terminal-{version}.tar.bz2"
        )

    def setup_run_environment(self, env):
        env.prepend_path("XDG_DATA_DIRS", self.prefix.share)
