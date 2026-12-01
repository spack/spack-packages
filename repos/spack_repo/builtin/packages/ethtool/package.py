# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class Ethtool(AutotoolsPackage):
    """Ethtool is a small utility for examining and tuning your ethernet-based
    network interface."""

    homepage = "https://www.kernel.org/pub/software/network/ethtool/"
    url = "https://github.com/Distrotech/ethtool/archive/v4.8.tar.gz"

    maintainers("robertexternbrink")

    license("GPL-2.0-only")

    version(
        "7.2",
        sha256="44256ddf4631ed08d816b7b8725f4b2e0f05e96b8c7ca64ee5c81449da2b6507",
        url="https://cdn.kernel.org/pub/software/network/ethtool/ethtool-7.2.tar.xz",
    )
    version("4.8", sha256="e4443c612b01b6c4891e21f55a59aa2d6da1c9915edcf067bb66a0855590e143")

    depends_on("c", type="build")  # generated

    depends_on("autoconf", type="build")
    depends_on("automake", type="build")
    depends_on("libtool", type="build")
    depends_on("m4", type="build")
    depends_on("pkgconfig", when="@5.6:", type="build")
    depends_on("libmnl", when="@5.6:")

    def autoreconf(self, spec, prefix):
        autoreconf("--install", "--verbose", "--force")
