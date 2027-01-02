# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class Libxfce4util(AutotoolsPackage):
    """Libxfce4util common  non-GTK+ utilities among the Xfce applications."""

    homepage = "https://docs.xfce.org/xfce/libxfce4util/start"
    url = "https://archive.xfce.org/src/xfce/libxfce4util/4.20/libxfce4util-4.20.1.tar.bz2"
    list_url = "https://archive.xfce.org/src/xfce/libxfce4util/"
    list_depth = 1

    maintainers("teaguesterling")

    license("LGPLv2", checked_by="teague")  # https://wiki.xfce.org/licenses/audit

    version("4.20.1", sha256="84bfc4daab9e466193540c3665eee42b2cf4d24e3f38fc3e8d1e0a2bebe3b8f1")
    version("4.18.0", sha256="1157ca717fd3dd1da7724a6432a4fb24af9cd922f738e971fd1fd36dfaeac3c9")
    version("4.16.0", sha256="60598d745d1fc81ff5ad3cecc3a8d1b85990dd22023e7743f55abd87d8b55b83")

    variant("introspection", default=True, description="Build with gobject-introspection support")
    variant("vala", default=True, description="Build with vala support")

    with default_args(type="build"):
        depends_on("c")
        depends_on("intltool@0.35.0:", when="@4.16:4.18")
        depends_on("gettext", when="@4.18:")

    with default_args(type=("run", "link", "build")):
        depends_on("pkgconfig")
        depends_on("glib@2")
        depends_on("gobject-introspection", when="+introspection")
        depends_on("vala", when="+vala")
        with when("@4.16"):
            depends_on("glib@2.50:")
            depends_on("gobject-introspection@1.60:", when="+introspection")
        with when("@4.18:"):
            depends_on("glib@2.66:")
            depends_on("gobject-introspection@1.66:", when="+introspection")
        with when("@4.19.4:"):
            depends_on("glib@2.72:")
            depends_on("gobject-introspection@1.72:", when="+introspection")

    def url_for_version(self, version):
        return f"https://archive.xfce.org/src/xfce/libxfce4util/{version.up_to(2)}/libxfce4util-{version}.tar.bz2"

    def configure_args(self):
        args = []

        args += self.enable_or_disable("introspection")
        args += self.enable_or_disable("vala")

        return args

    def setup_dependent_build_environment(
        self, env: EnvironmentModifications, dependent_spec: Spec
    ) -> None:
        env.prepend_path("XDG_DATA_DIRS", self.prefix.share)

    def setup_dependent_run_environment(
        self, env: EnvironmentModifications, dependent_spec: Spec
    ) -> None:
        env.prepend_path("XDG_DATA_DIRS", self.prefix.share)
