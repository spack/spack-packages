# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.makefile import MakefilePackage

from spack.package import *


class Passt(MakefilePackage):
    """Passt provides full, quasi-native network connectivity to
    virtual machines in user-mode without requiring any capabilities or privileges."""

    homepage = "https://passt.top"

    maintainers("robertexternbrink")

    license("GPL-2.0-or-later", checked_by="cmelone")

    version(
        "2026_10_02.cba3570",
        sha256="7b81892b1070521ed217de672cdce43d7a37436e6f850cd04f2b63919ac484b6",
        url="https://passt.top/passt/snapshot/passt-2026_10_02.cba3570.tar.gz",
    )
    version(
        "2025_01_21.4f2c8e7",
        sha256="1f3dc31502b4fa7c997c9f029e2472b7055bdee956f49551f4187fc75b7cbe13",
        url="https://passt.top/passt/snapshot/passt-2025_01_21.4f2c8e7.tar.gz",
    )

    depends_on("c", type="build", when="@2026_10_02.cba3570:")

    @when("@2026_10_02.cba3570:")
    def build(self, spec, prefix):
        make("all", f"VERSION={self.version}")

    def install(self, spec, prefix):
        if spec.satisfies("@2026_10_02.cba3570:"):
            make("install", f"prefix={prefix}", f"VERSION={self.version}")
            return

        mkdirp(prefix.bin)
        make()
        install("passt", prefix.bin)
        install("pasta", prefix.bin)
