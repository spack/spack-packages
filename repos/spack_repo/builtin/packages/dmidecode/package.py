# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.makefile import MakefilePackage

from spack.package import *


class Dmidecode(MakefilePackage):
    """Dmidecode reports information about your system's hardware
    as described in your system BIOS according to the SMBIOS/DMI standard. ."""

    homepage = "https://github.com/mirror/dmidecode"
    url = "https://github.com/mirror/dmidecode/archive/dmidecode-3-2.tar.gz"

    maintainers("robertexternbrink")

    license("GPL-2.0-or-later")

    version(
        "3.7",
        sha256="2c3aed12c85a1e6a9410d406d5e417c455466dc1bc7c89278bb32cf7cad91e8a",
        url="https://download.savannah.gnu.org/releases/dmidecode/dmidecode-3.7.tar.xz",
    )
    version("3-2", sha256="489d840d076785617a432649603aafa6358327f4376694c062b69dfa359bcc2d")

    depends_on("c", type="build")  # generated

    def install(self, spec, prefix):
        mkdirp(prefix.bin)
        install("dmidecode", prefix.bin)
