# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class Dracut(AutotoolsPackage):
    """dracut is used to create an initramfs image by copying tools and
    files from an installed system and combining it with the dracut
    framework."""

    homepage = "https://github.com/dracutdevs/dracut"
    url = "https://github.com/dracutdevs/dracut/archive/050.tar.gz"

    maintainers("robertexternbrink")

    license("GPL-2.0-or-later")

    version(
        "113",
        sha256="a476ed20c8675ab6fd760a8210b2393afca0321d411747f3976f54fbb4b436b3",
        url="https://github.com/dracut-ng/dracut/archive/refs/tags/113.tar.gz",
    )
    version("059", sha256="eabf0bb685420c1e1d5475b6855ef787104508f0135ff570312845256e0fcecf")
    version("050", sha256="f9dbf18597e5929221365964293212c8c9ffb7d84529c5a338c834ecab06e333")

    depends_on("c", type="build")  # generated

    depends_on("kmod")

    with when("@113:"):
        depends_on("kmod@23:")
        depends_on("pkgconfig", type="build")
        depends_on("ruby-asciidoctor", type="build")
        depends_on("rust", type="build")
        depends_on("cpio", type="run")

    def configure_args(self):
        if self.spec.satisfies("@113:"):
            return [
                "--enable-dracut-cpio",
                f"--systemdsystemunitdir={self.prefix.lib.systemd.system}",
            ]
        return []
