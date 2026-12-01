# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Qtkeychain(CMakePackage):
    """Platform-independent Qt API for storing passwords securely."""

    homepage = "https://github.com/frankosterfeld/qtkeychain"
    url = "https://github.com/frankosterfeld/qtkeychain/archive/v0.9.1.tar.gz"

    maintainers("robertexternbrink")

    license("BSD-2-Clause")

    version(
        "0.18.0",
        sha256="837af59f2b950760a73eff81ccae817f7d3051183b447438dc610bb984a41691",
        url="https://github.com/frankosterfeld/qtkeychain/archive/refs/tags/0.18.0.tar.gz",
    )
    version("0.9.1", sha256="9c2762d9d0759a65cdb80106d547db83c6e9fdea66f1973c6e9014f867c6f28e")

    depends_on("c", type="build")
    depends_on("cxx", type="build")

    depends_on("qt+dbus")
    depends_on("qt@5+tools", when="@0.18:")
    depends_on("libsecret")
    depends_on("libsecret@0.18:", when="@0.18: platform=linux")
    depends_on("cmake@3.16:", when="@0.18:", type="build")
    depends_on("pkgconfig", when="@0.18: platform=linux", type="build")

    def cmake_args(self):
        args = []
        if self.spec.satisfies("@0.18:"):
            # Keep the Qt 5 library used by QGIS and other existing consumers.
            args.append(self.define("BUILD_WITH_QT5", True))
        elif self.spec["qt"].version.up_to(1) == Version("4"):
            args.append("-DBUILD_WITH_QT4=ON")
        return args
