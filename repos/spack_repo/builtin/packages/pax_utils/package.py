# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.autotools import AutotoolsPackage
from spack_repo.builtin.build_systems.meson import MesonPackage

from spack.package import *


class PaxUtils(MesonPackage, AutotoolsPackage):
    """ELF utils that can check files for security relevant properties"""

    homepage = "https://wiki.gentoo.org/index.php?title=Project:Hardened/PaX_Utilities"
    url = "https://dev.gentoo.org/~vapier/dist/pax-utils-1.2.2.tar.xz"

    maintainers("robertexternbrink")

    license("GPL-2.0-only")

    build_system(
        conditional("meson", when="@1.3.11:"),
        conditional("autotools", when="@:1.3.3"),
        default="meson",
    )

    version(
        "1.3.11",
        sha256="0ca000bca244e22589e38f1db0daaeaf4cc8b2960381fc7cf673cc3296b8d6f5",
        url="https://distfiles.gentoo.org/pub/proj/toolchain/pax-utils/pax-utils-1.3.11.tar.xz",
    )
    version("1.3.3", sha256="eeca7fbd98bc66bead4a77000c2025d9f17ea8201b84245882406ce00b9b6b14")
    version("1.2.2", sha256="7f4a7f8db6b4743adde7582fa48992ad01776796fcde030683732f56221337d9")

    depends_on("c", type="build")  # generated

    def meson_args(self):
        return [
            "-Dlddtree_implementation=sh",
            "-Duse_libcap=disabled",
            "-Duse_seccomp=false",
            "-Dbuild_manpages=disabled",
            "-Duse_fuzzing=false",
            f"-Dtests={str(self.run_tests).lower()}",
        ]
