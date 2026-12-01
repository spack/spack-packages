# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage
from spack_repo.builtin.build_systems.gnu import GNUMirrorPackage

from spack.package import *


class Ed(AutotoolsPackage, GNUMirrorPackage):
    """GNU ed is a line-oriented text editor. It is used to create,
    display, modify and otherwise manipulate text files, both
    interactively and via shell scripts."""

    homepage = "https://www.gnu.org/software/ed"

    maintainers("robertexternbrink")

    gnu_mirror_path = "ed/ed-1.4.tar.gz"

    license("GPL-2.0-or-later")

    version(
        "1.22.6",
        sha256="3f33b22135219c39c3c695f7b7171c2567d3e2a17c798c0a90607320cbb268f2",
        url="https://ftp.gnu.org/gnu/ed/ed-1.22.6.tar.lz",
        extension="tar.lz",
        expand=False,
    )
    version("1.4", sha256="db36da85ee1a9d8bafb4b041bd4c8c11becba0c43ec446353b67045de1634fda")

    depends_on("c", type="build")  # generated
    depends_on("cxx", when="@:1.4", type="build")
    depends_on("xz@5.4:", when="@1.22.6", type="build")
    depends_on("diffutils", when="@1.22.6", type="test")

    parallel = False

    @run_before("autoreconf", when="@1.22.6")
    def unpack_lzip_archive(self):
        tarball = join_path(self.stage.path, f"ed-{self.version}.tar")
        xz = Executable(self.spec["xz"].prefix.bin.xz)
        xz("-dc", self.stage.archive_file, output=tarball)
        with working_dir(self.stage.source_path):
            tar = which("tar", required=True)
            tar("-xf", tarball, "--strip-components=1")

    def configure_args(self):
        args = [f"CC={spack_cc}"]
        if self.spec.satisfies("@:1.4"):
            args.append(f"CXX={spack_cxx}")
        return args
