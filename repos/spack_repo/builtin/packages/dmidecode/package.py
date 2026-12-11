# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.makefile import MakefilePackage

from spack.package import *


class Dmidecode(MakefilePackage):
    """Dmidecode reports information about your system's hardware
    as described in your system BIOS according to the SMBIOS/DMI standard. ."""

    homepage = "https://github.com/mirror/dmidecode"
    url = "https://download.savannah.gnu.org/releases/dmidecode/dmidecode-3.7.tar.xz"

    maintainers("robertexternbrink")

    license("GPL-2.0-or-later")

    version("3.7", sha256="2c3aed12c85a1e6a9410d406d5e417c455466dc1bc7c89278bb32cf7cad91e8a")
    version("3-2", sha256="077006fa2da0d06d6383728112f2edef9684e9c8da56752e97cd45a11f838edd")

    depends_on("c", type="build")  # generated

    def url_version(self, version):
        return str(version.dotted)

    def install(self, spec, prefix):
        mkdirp(prefix.bin)
        install("dmidecode", prefix.bin)
