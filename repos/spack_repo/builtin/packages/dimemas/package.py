# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage
from spack_repo.builtin.packages.boost.package import Boost

from spack.package import *


class Dimemas(AutotoolsPackage):
    """High-abstracted network simulator for message-passing programs."""

    homepage = "https://tools.bsc.es/dimemas"
    url = "https://ftp.tools.bsc.es/dimemas/dimemas-5.4.1-src.tar.bz2"

    license("LGPL-2.1-or-later")

    version("5.6.0", sha256="e886b518f865b98bdfc0ed66453ef5d55a15b474b044cc2fd2d4ddc1188e5a21")
    version("5.5.0", sha256="062ed79bea9caaffe588f1f6959e235208902eeadab855d5c62b9074b93ea899")
    version("5.4.2", sha256="735a9b556103893a14a2316b56f4fe670564f82a0deabb08bf54f992360413d1")
    version("5.4.1", sha256="ad584310a9a9e789484386ea7fe874bcd979f7a5c2948dc35bb3fe743880cd44")
    deprecated("@5.4.1:5.5.0", reason="retired", msg="use @5.6.0, which is maintained")

    depends_on("c", type="build")  # generated
    depends_on("cxx", type="build")  # generated

    depends_on("autoconf", type="build")
    depends_on("automake", type="build")
    depends_on("libtool", type="build")
    depends_on("m4", type="build")

    depends_on(Boost.with_default_variants)
    depends_on("java", type=("build", "run"))

    def configure_args(self):
        spec = self.spec

        args = [
            f"--with-boost={spec['boost'].prefix}",
            f"JAVA={spec['java'].prefix.bin}/java",
            f"JAVAC={spec['java'].prefix.bin}/javac",
            f"JAR={spec['java'].prefix.bin}/jar",
            "--enable-irecv-startup",
            "--enable-wait-logical-recv",
        ]

        return args
