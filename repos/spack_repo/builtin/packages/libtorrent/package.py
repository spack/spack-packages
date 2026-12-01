# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class Libtorrent(AutotoolsPackage):
    """LibTorrent is a BitTorrent library written in C++,
    with a focus on high performance and good code."""

    homepage = "https://github.com/rakshasa/libtorrent"
    url = "https://github.com/rakshasa/libtorrent/archive/v0.13.8.tar.gz"

    maintainers("robertexternbrink")

    license("GPL-2.0-or-later")

    version(
        "0.16.29",
        sha256="6e920be2d548d1b4a57221566d7297c656812f1ffade38f0e633d05a3fc12583",
        url="https://github.com/rakshasa/rtorrent/releases/download/v0.16.29/libtorrent-0.16.29.tar.gz",
    )
    version("0.13.8", sha256="0f6c2e7ffd3a1723ab47fdac785ec40f85c0a5b5a42c1d002272205b988be722")

    depends_on("c", type="build")
    depends_on("cxx", type="build")  # generated

    depends_on("pkgconfig", type="build")
    depends_on("zlib-api")
    depends_on("openssl")
    depends_on("curl", when="@0.16.0:")
    depends_on("cppunit", type="test")

    def autoreconf(self, spec, prefix):
        if spec.satisfies("@:0.16.28"):
            bash = which("bash", required=True)
            bash("./autogen.sh")
