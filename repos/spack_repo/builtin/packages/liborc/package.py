# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.meson import MesonPackage

from spack.package import *


class Liborc(MesonPackage):
    """The Optimized Inner Loop Runtime Compiler provides a portable
    assembly language for generating SIMD code at runtime."""

    homepage = "https://gstreamer.freedesktop.org/modules/orc.html"
    url = "https://gstreamer.freedesktop.org/src/orc/orc-0.4.44.tar.xz"

    license("BSD-2-Clause AND BSD-3-Clause")

    version("0.4.44", sha256="4aeb97aea2b58224029dc2b23d7d064cfa990cb4fb8c4da440bcbe9c95bc5d2d")

    depends_on("c", type="build")
    depends_on("meson@1.3:", type="build")

    def meson_args(self):
        return [
            "-Dhotdoc=disabled",
            "-Dexamples=disabled",
            "-Dbenchmarks=disabled",
            f"-Dtests={'enabled' if self.run_tests else 'disabled'}",
        ]
