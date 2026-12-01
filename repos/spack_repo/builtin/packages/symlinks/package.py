# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.makefile import MakefilePackage

from spack.package import *


class Symlinks(MakefilePackage):
    """Scan or change symbolic links."""

    homepage = "https://github.com/brandt/symlinks"
    url = "https://ibiblio.org/pub/Linux/utils/file/symlinks-1.4.tar.gz"

    maintainers("robertexternbrink")

    license("MIT", when="@1.4.3:")

    version(
        "1.4.3",
        sha256="27105b2898f28fd53d52cb6fa77da1c1f3b38e6a0fc2a66bf8a25cd546cb30b2",
        url="https://github.com/brandt/symlinks/archive/refs/tags/v1.4.3.tar.gz",
    )
    version("1.4", sha256="b0bb689dd0a2c46d9a7dd111b053707aba7b9cf29c4f0bad32984b14bdbe0399")

    depends_on("c", type="build")  # generated

    @property
    def build_targets(self):
        return [f"CC={spack_cc}"]

    def install(self, spec, prefix):
        mkdirp(prefix.bin)
        mkdirp(prefix.man.man8)
        install("symlinks", prefix.bin)
        install("symlinks.8", prefix.man.man8)
