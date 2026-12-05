# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Aom(CMakePackage):
    """Alliance for Open Media AOM AV1 Codec Library"""

    homepage = "https://aomedia.googlesource.com/aom"
    git = "https://aomedia.googlesource.com/aom"

    license("BSD-2-Clause AND AOM-Patent-License-1.0", checked_by="tgamblin")

    version("3.15.3", tag="v3.15.3", commit="b141d9c45db236335351c8a4b2a14b3ade27c937")
    version("3.12.1", tag="v3.12.1", commit="10aece4157eb79315da205f39e19bf6ab3ee30d0")

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("nasm", type="build")

    # https://aomedia.issues.chromium.org/issues/448994065
    patch(
        "https://aomedia-review.googlesource.com/changes/aom~208001/revisions/1/patch?download&raw",
        sha256="fa4f9988f288f99ca3297818c7642d91248f8c9680087206a1128c44a9f9c538",
        when="@:3.13.1 %nasm@3:",
    )

    def cmake_args(self):
        args = []
        args.append("-DBUILD_SHARED_LIBS=ON")
        return args
