# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)
import re

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage
from spack_repo.builtin.build_systems.gnu import GNUMirrorPackage

from spack.package import *


class Which(AutotoolsPackage, GNUMirrorPackage):
    """GNU which - is a utility that is used to find which executable (or
    alias or shell function) is executed when entered on the shell prompt."""

    homepage = "https://savannah.gnu.org/projects/which/"

    maintainers("robertexternbrink")

    gnu_mirror_path = "which/which-2.21.tar.gz"

    license("GPL-3.0")

    version("2.26", sha256="758dc7d6fb44b9a2812a2884cacc6d19227dd3258d165357381a752cfa94f4b2")
    version("2.25", sha256="1cb83e4f702e60b8211ab5ec4c2afbab1b1dec80209456a7d2faf7584ed225ea")
    version("2.23", sha256="a2c558226fc4d9e4ce331bd2fd3c3f17f955115d2c00e447618a4ef9978a2a73")
    version("2.21", sha256="f4a245b94124b377d8b49646bf421f9155d36aa7614b6ebf83705d3ffc76eaad")

    depends_on("c", type="build")  # generated
    # The bundled cwm4 macros check for a C++ preprocessor even though which is written in C.
    depends_on("cxx", type="build", when="@2.22:")

    # https://lists.gnu.org/archive/html/which-bugs/2025-03/msg00000.html
    patch("c23-getopt.patch", when="@2.23:2.25")

    executables = ["which"]

    @classmethod
    def determine_version(cls, exe):
        output = Executable(exe)("--version", output=str, error=str)
        match = re.search(r"GNU which v(\d+.\d+)", output)
        return match.group(1) if match else None
