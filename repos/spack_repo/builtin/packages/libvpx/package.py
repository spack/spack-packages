# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class Libvpx(AutotoolsPackage):
    """libvpx is a free software video codec library from Google and the
    Alliance for Open Media.
    It serves as the reference software implementation for the VP8 and VP9
    video coding formats, and for AV1 a special fork named libaom that was
    stripped of backwards compatibility.
    """

    homepage = "https://chromium.googlesource.com/webm/libvpx"
    url = "https://github.com/webmproject/libvpx/archive/refs/tags/v1.10.0.tar.gz"

    license("BSD-3-Clause")

    version("1.17.0", sha256="1020f184046187baa2985dbde38e0691f49c44088bca7a1842b0236c6081dc0a")
    version(
        "1.14.1",
        sha256="901747254d80a7937c933d03bd7c5d41e8e6c883e0665fadcb172542167c7977",
        deprecated=True,
    )

    variant("pic", default=True, description="Produce position-independent code (for shared libs)")

    depends_on("c", type="build")  # generated
    depends_on("cxx", type="build")  # generated

    depends_on("diffutils", type="build")
    depends_on("perl", type="build")
    depends_on("yasm", type="build", when="target=x86:,x86_64:")

    def configure_args(self):
        extra_args = []
        if self.spec.satisfies("target=x86:,x86_64:"):
            extra_args.append("--as=yasm")
        if self.spec.satisfies("+pic"):
            extra_args.append("--enable-pic")
        return extra_args
