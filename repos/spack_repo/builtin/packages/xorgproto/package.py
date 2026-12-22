# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)
from spack_repo.builtin.build_systems.meson import MesonPackage
from spack_repo.builtin.build_systems.xorg import XorgPackage

from spack.package import *


class Xorgproto(MesonPackage, XorgPackage):
    """X Window System unified protocol definitions replacing standalone protos"""

    homepage = "https://gitlab.freedesktop.org/xorg/proto/xorgproto"
    xorg_mirror_path = "proto/xorgproto-2024.1.tar.gz"

    maintainers("teaguesterling")

    license("OTHER", checked_by="teaguesterling")

    version("2026.1", sha256="7fa90e48cbaca6bc4c99d176e88c5c147ab0ed42358e14a0869ee9c8a610ae7e")
    version("2024.1", sha256="4f6b9b4faf91e5df8265b71843a91fc73dc895be6210c84117a996545df296ce")

    variant("legacy", default=False, description="Install obsolete protocol headers")

    depends_on("meson@0.56:", type="build")
    depends_on("util-macros", type="build")

    def meson_args(self):
        return [f"-Dlegacy={str(self.spec.satisfies('+legacy')).lower()}"]
