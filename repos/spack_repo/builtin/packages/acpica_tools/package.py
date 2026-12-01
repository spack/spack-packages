# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.makefile import MakefilePackage

from spack.package import *


class AcpicaTools(MakefilePackage):
    """User space tools for the ACPI Component Architecture."""

    homepage = "https://open-acpica.github.io/"
    url = "https://github.com/ahs3/acpica-tools/archive/upstream/20200528.tar.gz"

    maintainers("robertexternbrink")

    license("BSD-3-Clause OR GPL-2.0-only", when="@20260930:")

    version(
        "20260930",
        sha256="aa18901b92e30749be0edc3081c8d550c61fce4fa37546fc6a65d367a4ae71a5",
        url="https://github.com/open-acpica/acpica/releases/download/20260930/acpica-unix-20260930.tar.gz",
    )
    version("20200528", sha256="07cd3e370b695ab787d25a7165e37eb7b150dca7908f047a6a6486d216cf05a8")
    version("20200430", sha256="e3118583bf6e4bb4745d642a863cce1b4fcfdf67558e4ae53df367b7e26b89ac")

    depends_on("c", type="build")  # generated

    depends_on("flex", type="build")
    depends_on("bison", type="build")

    def install(self, spec, prefix):
        make(f"PREFIX={prefix}", "install")
