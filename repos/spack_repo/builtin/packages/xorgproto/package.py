# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)
from spack_repo.builtin.build_systems import autotools, meson
from spack_repo.builtin.build_systems.autotools import AutotoolsPackage
from spack_repo.builtin.build_systems.meson import MesonPackage
from spack_repo.builtin.build_systems.xorg import XorgPackage

from spack.package import *


class Xorgproto(MesonPackage, AutotoolsPackage, XorgPackage):
    """X Window System unified protocol definitions replacing standalone protos"""

    homepage = "https://gitlab.freedesktop.org/xorg/proto/xorgproto"
    xorg_mirror_path = "proto/xorgproto-2024.1.tar.gz"

    maintainers("teaguesterling")

    license("OTHER", checked_by="teaguesterling")

    version("2026.1", sha256="7fa90e48cbaca6bc4c99d176e88c5c147ab0ed42358e14a0869ee9c8a610ae7e")
    version("2024.1", sha256="4f6b9b4faf91e5df8265b71843a91fc73dc895be6210c84117a996545df296ce")
    # Oldest release, so that dependents have to state it when they need newer protocols
    version("2018.1", sha256="a386126eee0cd91ccb09117144b5b207e9d067983abfd38210ae91e377c32c49")

    # The 2018.1 tarball does not include the meson files
    build_system(
        conditional("meson", when="@2018.2:"),
        conditional("autotools", when="@:2018.1"),
        default="meson",
    )

    variant("legacy", default=False, description="Install obsolete protocol headers")

    conflicts(
        "+legacy",
        when="@2018.1",
        msg="the 2018.1 tarball lacks man/Xprint.man, needed for +legacy",
    )

    depends_on("util-macros", type="build")

    with when("build_system=meson"):
        depends_on("meson@0.56:", type="build")

    with when("build_system=autotools"):
        depends_on("c", type="build")
        depends_on("pkgconfig", type="build")


class MesonBuilder(meson.MesonBuilder):
    def meson_args(self):
        return [f"-Dlegacy={str(self.spec.satisfies('+legacy')).lower()}"]


class AutotoolsBuilder(autotools.AutotoolsBuilder):
    def configure_args(self):
        return self.enable_or_disable("legacy")
