# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class Libnova(AutotoolsPackage):
    """ "libnova is a general purpose, double precision, Celestial Mechanics,
    Astrometry and Astrodynamics library."""

    homepage = "https://libnova.sourceforge.net"
    url = "https://sourceforge.net/projects/libnova/files/libnova/v%200.15.0/libnova-0.15.0.tar.gz/download"

    maintainers("robertexternbrink")

    license("LGPL-2.0-only")

    version(
        "0.16",
        sha256="5dea5b29cba777ab8de4fd30cdfdbc1728fe1b3c573902270c1106bad55439a2",
        url="https://deb.debian.org/debian/pool/main/libn/libnova/libnova_0.16.orig.tar.xz",
    )
    version("0.15.0", sha256="7c5aa33e45a3e7118d77df05af7341e61784284f1e8d0d965307f1663f415bb1")

    depends_on("c", type="build")  # generated

    depends_on("m4")
    depends_on("autoconf")
    depends_on("automake")
    depends_on("libtool")

    force_autoreconf = True

    @run_before("autoreconf", when="@=0.16")
    def write_release_version(self):
        with open(".tarball-version", "w") as version_file:
            version_file.write(f"{self.version}\n")
