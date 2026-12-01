# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Aom(CMakePackage):
    """Alliance for Open Media AOM AV1 Codec Library"""

    homepage = "https://aomedia.googlesource.com/aom"
    git = "https://aomedia.googlesource.com/aom"

    maintainers("robertexternbrink")

    license("BSD-2-Clause AND AOM-Patent-License-1.0", checked_by="tgamblin")

    version(
        "3.15.3",
        sha256="12c01dc731ed7b5a999e28120b45bf58a002ba3435a4ba2cfbc1e084a27c9c04",
        url="https://storage.googleapis.com/aom-releases/libaom-3.15.3.tar.gz",
    )
    version(
        "3.12.1", tag="v3.12.1", commit="10aece4157eb79315da205f39e19bf6ab3ee30d0", deprecated=True
    )

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("cmake@3.16:", type="build")
    depends_on("nasm", type="build")
    depends_on("perl", type="build")

    patch("gtest-link-threads.patch", when="@=3.15.3 platform=linux")

    def cmake_args(self):
        args = []
        args.append("-DBUILD_SHARED_LIBS=ON")
        return args
