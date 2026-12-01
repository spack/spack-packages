# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems import autotools, cmake
from spack_repo.builtin.build_systems.autotools import AutotoolsPackage
from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Httping(AutotoolsPackage, CMakePackage):
    """Httping is like 'ping' but for http-requests. Give it an url,
    and it'll show you how long it takes to connect, send a request
    and retrivee the reply(only the headers), Be aware that the
    transmission across the network also takes time! So it measures
    the latency. of the webserver + network. It supports, of course,
    IPv6. httping was analyzed by Coverity Scan for software defects."""

    homepage = "https://www.vanheusden.com/httping/"
    url = "https://github.com/flok99/httping/archive/2.5.tar.gz"

    maintainers("robertexternbrink")

    license("GPL-2.0-or-later", when="@:2.5")
    license("AGPL-3.0-only", when="@4.2:")

    build_system(
        conditional("autotools", when="@:2.5"),
        conditional("cmake", when="@3.5:"),
        default="cmake",
    )

    version(
        "4.4.0",
        sha256="87fa2da5ac83c4a0edf4086161815a632df38e1cc230e1e8a24a8114c09da8fd",
        url="https://github.com/folkertvanheusden/HTTPing/archive/refs/tags/v4.4.0.tar.gz",
    )
    version("2.5", sha256="2ad423097fa7a0d2d20a387050e34374326a703dddce897e152a8341e47ea500")
    version("2.3.4", sha256="45ed71a72fd8c9c3975e49706c739395f75e3977b91f96e7e25652addfa0f242")
    version("2.3.3", sha256="b76ec14cb4f6cd29b60a974254f4be37ed721c1660ecde9f6aac516ba521ab86")
    version("2.3.1", sha256="90e86ca98f6c6bd33bd23a0eeda6f994dd8d147971d402da2733746c9b6ee61c")
    version("2.3", sha256="5d87e59e5d9e216346769471b581f289eac5e49cfc969407c199761367553ca8")

    depends_on("c", type="build")
    depends_on("openssl")
    depends_on("cmake@3.12:", type="build", when="@4.4:")

    patch("feature-macro.patch", when="@=4.4.0")


class AutotoolsBuilder(autotools.AutotoolsBuilder):
    def install(self, pkg, spec, prefix):
        pkg.module.make("install", "PREFIX={0}".format(prefix))


class CMakeBuilder(cmake.CMakeBuilder):
    def cmake_args(self):
        return [
            self.define("USE_SSL", True),
            self.define("CMAKE_INSTALL_MANDIR", "share/man/man1"),
        ]
