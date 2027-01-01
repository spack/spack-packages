# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.makefile import MakefilePackage

from spack.package import *


class Bfs(MakefilePackage):
    """BFS is a breadth-first variant of the UNIX find command that offers
    consistent, intuitive behavior and improved performance."""

    homepage = "https://github.com/tavianator/bfs"
    url = "https://github.com/tavianator/bfs/archive/refs/tags/3.0.1.tar.gz"
    git = "https://github.com/tavianator/bfs.git"

    maintainers("alecbcs")

    license("0BSD")

    version("main", branch="main")
    version("4.1.7", sha256="7b17e3ff2fac9a41ca9f06f61cfa1c7bd2474ad583fcbbee6e6d72fa8572c837")
    version("4.1.6", sha256="5b706e1b362c1f05093e1436b396fc8129c6e456a112b9e4a06fd7916f19baaf")
    version("4.1.5", sha256="8c3dcc9a7998c7a5550fbbc792f4e090748cf57ea5d118215da2f537b78d36fd")
    version("4.1.4", sha256="0cac6849efb8a9447268fb273de3fab38f8460adb26a1770934e3f325fab8f5d")
    version("4.1.3", sha256="64ed282aa3a1e05f10c9888943857cb1b0fb783e12ffd15500249383f13ea5b6")
    version("4.1.2", sha256="4dc9846bbd23acdad4bafb279416b4a60aee98829ab6c5a1380006ab28894f3d")
    version("4.1", sha256="7a2ccafc87803b6c42009019e0786cb1307f492c2d61d2fcb0be5dcfdd0049da")
    version("4.0.6", sha256="446a0a1a5bcbf8d026aab2b0f70f3d99c08e5fe18d3c564a8b7d9acde0792112")
    version("4.0.5", sha256="f7d9ebff00d9a010a5d6cc9b7bf1933095d7e5c0b11a8ec48c96c7ed8f993e5f")
    version("4.0.4", sha256="209da9e9f43d8fe30fd689c189ea529e9d6b5358ce84a63a44721003aea3e1ca")
    version("4.0.1", sha256="8117b76b0a967887278a11470cbfa9e7aeae98f11a7eeb136f456ac462e5ba23")
    version("3.1.1", sha256="d73f345c1021e0630e0db930a3fa68dd1f968833037d8471ee1096e5040bf91b")
    version("3.1", sha256="aa6a94231915d3d37e5dd62d194cb58a575a8f45270020f2bdd5ab41e31d1492")
    version("3.0.4", sha256="7196f5a624871c91ad051752ea21043c198a875189e08c70ab3167567a72889d")
    version("3.0.2", sha256="d3456a9aeecc031064db0dbe012e55a11eb97be88d0ab33a90e570fe66457f92")
    version("3.0.1", sha256="a38bb704201ed29f4e0b989fb2ab3791ca51c3eff90acfc31fff424579bbf962")

    depends_on("c", type="build")
    depends_on("sed", type="build")

    depends_on("oniguruma")

    depends_on("acl", when="platform=linux")
    depends_on("attr", when="platform=linux")
    depends_on("libcap", when="platform=linux")
    depends_on("liburing@2.4:", when="platform=linux @3.1:")

    # Sanity checks
    sanity_check_is_file = ["bin/bfs"]
    sanity_check_is_dir = ["share/man/man1"]

    @run_before("build", when="@4:")
    def configure(self):
        """Configure for version 4.0 and later."""
        args = ["--enable-release", f"--prefix={self.prefix}"]

        configure_exe = Executable("./configure")
        configure_exe(*args)

    @property
    def install_targets(self):
        """Return install targets based on version."""
        if self.spec.satisfies("@:3"):
            return ["install", f"PREFIX={self.prefix}"]
        return ["install"]

    def test_version(self):
        """Check bfs can run and report its version."""
        bfs = which(self.prefix.bin.bfs)
        out = bfs("--version", output=str.split, error=str.split)
        assert str(self.spec.version) in out
