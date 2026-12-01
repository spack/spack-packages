# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.makefile import MakefilePackage

from spack.package import *


class StressNg(MakefilePackage):
    """stress-ng will stress test a computer system in various
    selectable ways. It was designed to exercise various physical
    subsystems of a computer as well as the various operating system
    kernel interfaces."""

    homepage = "https://github.com/ColinIanKing/stress-ng"
    url = "https://github.com/ColinIanKing/stress-ng/archive/refs/tags/V0.19.04.tar.gz"

    maintainers("robertexternbrink")

    license("GPL-2.0-or-later")

    version("0.22.02", sha256="860004ce7484311b3296fc52796fbbc34dfb7f644a769bbd4e03935b7a1b0ccb")
    version("0.19.04", sha256="3761ae901b2a81dcdb3f5363b8d98f288c03ae320a697b6d7ffef01a48845f05")
    version("0.12.06", sha256="ad15205e7e57cec0b00643a17329d74fe75055bb76267558830b32e31d0a584f")

    depends_on("c", when="@0.22.02:", type="build")
    depends_on("libaio")
    depends_on("libbsd")
    depends_on("judy")
    depends_on("libatomic-ops")
    depends_on("zlib-api")
    depends_on("keyutils")
    depends_on("libgcrypt")
    depends_on("libcap")

    conflicts("platform=darwin", msg="stress-ng is linux-only")

    def install(self, spec, prefix):
        mkdir(prefix.bin)
        mkdirp(prefix.man.man1)
        mkdirp(join_path(prefix.share, "stress-ng", "example-jobs"))
        mkdirp(join_path(prefix.share, "bash-completion", "completions"))
        install("stress-ng", prefix.bin)
        install("stress-ng.1", prefix.man.man1)
        install_tree("example-jobs", join_path(prefix.share, "stress-ng"))
        install(
            "bash-completion/stress-ng", join_path(prefix.share, "bash-completion", "completions")
        )
