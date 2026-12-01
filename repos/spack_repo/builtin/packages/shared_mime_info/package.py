# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage
from spack_repo.builtin.build_systems.meson import MesonPackage

from spack.package import *


class SharedMimeInfo(MesonPackage, AutotoolsPackage):
    """Database of common MIME types."""

    homepage = "https://freedesktop.org/wiki/Software/shared-mime-info"
    url = "https://people.freedesktop.org/~hadess/shared-mime-info-1.8.tar.xz"

    maintainers("robertexternbrink")

    license("GPL-2.0-or-later")

    build_system(
        conditional("meson", when="@2:"),
        conditional("autotools", when="@:1"),
        default="meson",
    )

    version(
        "2.5.1",
        sha256="ea248ea157b7fa0165f4fe282c84919fa84c3f175553642f229c8f1ab7539128",
        url="https://gitlab.freedesktop.org/xdg/shared-mime-info/-/archive/2.5.1/shared-mime-info-2.5.1.tar.gz",
    )
    version("1.10", sha256="c625a83b4838befc8cafcd54e3619946515d9e44d63d61c4adf7f5513ddfbebf")
    version("1.9", sha256="5c0133ec4e228e41bdf52f726d271a2d821499c2ab97afd3aa3d6cf43efcdc83")
    version("1.8", sha256="2af55ef1a0319805b74ab40d331a3962c905477d76c086f49e34dc96363589e9")

    depends_on("c", type="build")  # generated
    depends_on("cxx", type="build", when="@2.5.1:")

    parallel = False

    depends_on("glib")
    depends_on("libxml2")
    depends_on("intltool", type="build", when="build_system=autotools")
    depends_on("meson@0.49.0:", type="build", when="build_system=meson")
    depends_on("gettext", type="build")
    depends_on("pkgconfig", type="build")

    def meson_args(self):
        return ["-Dbuild-tests=false", "-Dbuild-spec=false", "-Dupdate-mimedb=true"]

    def setup_dependent_build_environment(
        self, env: EnvironmentModifications, dependent_spec: Spec
    ) -> None:
        env.prepend_path("XDG_DATA_DIRS", self.prefix.share)

    def setup_dependent_run_environment(
        self, env: EnvironmentModifications, dependent_spec: Spec
    ) -> None:
        env.prepend_path("XDG_DATA_DIRS", self.prefix.share)
