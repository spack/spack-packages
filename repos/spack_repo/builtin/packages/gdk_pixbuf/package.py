# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.meson import MesonPackage

from spack.package import *


class GdkPixbuf(MesonPackage):
    """The Gdk Pixbuf is a toolkit for image loading and pixel buffer manipulation. It is used by
    GTK+ 2 and GTK+ 3 to load and manipulate images. In the past it was distributed as part of
    GTK+ 2 but it was split off into a separate package in preparation for the change to GTK+ 3."""

    homepage = "https://gitlab.gnome.org/GNOME/gdk-pixbuf"
    url = "https://download.gnome.org/sources/gdk-pixbuf/2.42/gdk-pixbuf-2.42.12.tar.xz"
    git = "https://gitlab.gnome.org/GNOME/gdk-pixbuf"
    list_url = "https://download.gnome.org/sources/gdk-pixbuf/"
    list_depth = 1

    license("LGPL-2.1-or-later", checked_by="wdconinc")

    version("2.44.8", sha256="919f529512961a12e81cd4b4b466a48c3933469e7f9a310c6513cd4fb252ba3c")
    # CVE-2025-7345
    version(
        "2.42.12",
        sha256="b9505b3445b9a7e48ced34760c3bcb73e966df3ac94c95a148cb669ab748e3c7",
        deprecated=True,
    )

    variant("tiff", default=False, description="Enable TIFF support(partially broken)")
    # Man page creation was getting docbook errors, see issue #18853
    variant("man", default=False, description="Enable man page creation")
    variant("xpm", default=True, description="Enable xpm creation")

    depends_on("c", type="build")

    with default_args(type="build"):
        depends_on("meson@0.55.3:")
        depends_on("meson@1.5:", when="@2.43.3:")
        depends_on("pkgconfig")
        depends_on("libxslt", when="+man")
        depends_on("docbook-xsl@1.79.2:", when="+man")

    depends_on("shared-mime-info", when="platform=linux")
    depends_on("gettext")
    depends_on("glib@2.38.0:")
    depends_on("jpeg")
    depends_on("libpng")
    depends_on("zlib-api")
    depends_on("libtiff", when="+tiff")
    depends_on("gobject-introspection")

    # Replace the docbook stylesheet URL with the one that our docbook-xsl package uses/recognizes.
    patch("docbook-cdn.patch", when="+man")

    def url_for_version(self, version):
        url = "https://download.gnome.org/sources/gdk-pixbuf/{0}/gdk-pixbuf-{1}.tar.xz"
        return url.format(version.up_to(2), version)

    def setup_run_environment(self, env: EnvironmentModifications) -> None:
        env.prepend_path("XDG_DATA_DIRS", self.prefix.share)
        env.prepend_path("GI_TYPELIB_PATH", join_path(self.prefix.lib, "girepository-1.0"))

    def setup_dependent_build_environment(
        self, env: EnvironmentModifications, dependent_spec: Spec
    ) -> None:
        env.prepend_path("XDG_DATA_DIRS", self.prefix.share)
        env.prepend_path("GI_TYPELIB_PATH", join_path(self.prefix.lib, "girepository-1.0"))

    def meson_args(self):
        args = [f"-Dman={'true' if self.spec.satisfies('+man') else 'false'}"]
        if self.spec.satisfies("@2.42.9:"):
            args.append(f"-Dtests={'true' if self.run_tests else 'false'}")
        if self.spec.satisfies("@2.43.2:"):
            args.append("-Dglycin=disabled")
        if self.spec.satisfies("+xpm"):
            args.append(f"-Dothers={'enabled'}")
        return args

    def setup_build_environment(self, env: EnvironmentModifications) -> None:
        # The "post-install.sh" script uses gdk-pixbuf-query-loaders,
        # which was installed earlier.
        env.prepend_path("PATH", self.prefix.bin)
