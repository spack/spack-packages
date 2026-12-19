# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.meson import MesonPackage

from spack.package import *


class Graphene(MesonPackage):
    """A library of vector, matrix, and geometry types for graphics applications."""

    homepage = "https://ebassi.github.io/graphene/"
    url = "https://download.gnome.org/sources/graphene/1.10/graphene-1.10.8.tar.xz"

    license("MIT")

    version("1.10.8", sha256="a37bb0e78a419dcbeaa9c7027bcff52f5ec2367c25ec859da31dfde2928f279a")

    depends_on("c", type="build")
    depends_on("meson@0.55.3:", type="build")
    depends_on("pkgconfig", type="build")
    depends_on("glib@2.30:")
    depends_on("gobject-introspection", type="build")

    def meson_args(self):
        tests = "true" if self.run_tests else "false"
        return [
            "-Dgobject_types=true",
            "-Dintrospection=enabled",
            f"-Dtests={tests}",
            f"-Dinstalled_tests={tests}",
        ]

    def setup_dependent_build_environment(
        self, env: EnvironmentModifications, dependent_spec: Spec
    ) -> None:
        env.prepend_path("XDG_DATA_DIRS", self.prefix.share)

    def setup_run_environment(self, env: EnvironmentModifications) -> None:
        env.prepend_path("GI_TYPELIB_PATH", self.prefix.lib.join("girepository-1.0"))
