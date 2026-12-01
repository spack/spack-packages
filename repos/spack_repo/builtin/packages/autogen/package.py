# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage
from spack_repo.builtin.build_systems.gnu import GNUMirrorPackage

from spack.package import *


class Autogen(AutotoolsPackage, GNUMirrorPackage):
    """AutoGen is a tool designed to simplify the creation and maintenance of
    programs that contain large amounts of repetitious text. It is especially
    valuable in programs that have several blocks of text that must be kept
    synchronized."""

    homepage = "https://www.gnu.org/software/autogen/index.html"
    gnu_mirror_path = "autogen/rel5.18.12/autogen-5.18.12.tar.gz"
    list_url = "https://ftp.gnu.org/gnu/autogen"
    list_depth = 1

    maintainers("robertexternbrink")

    license("GPL-3.0-only")

    version("5.18.16", sha256="e23c5bbd0ac83079ae2ef6eb3fd1948fecce718ac853025607a3ab0395538406")
    version("5.18.12", sha256="805c20182f3cb0ebf1571d3b01972851c56fb34348dfdc38799fd0ec3b2badbe")

    variant("xml", default=True, description="Enable XML support")

    depends_on("c", type="build")  # generated

    depends_on("diffutils", when="@5.18.16", type="build")
    depends_on("file", when="@5.18.16", type="build")
    depends_on("perl", type=("build", "run"))
    depends_on("pkgconfig", type="build")
    depends_on("which", type="build")

    depends_on("guile@1.8:2.0", when="@:5.18.14")
    depends_on("guile@1.8:2.2", when="@5.18.16:")
    depends_on("libxml2", when="+xml")

    @run_before("configure", when="@5.18.16")
    def use_file_from_path(self):
        filter_file("/usr/bin/file", "file", self.configure_abs_path, string=True)

    def configure_args(self):
        spec = self.spec

        args = [
            # `make check` fails without this
            # Adding a gettext dependency does not help
            "--disable-nls"
        ]

        if spec.satisfies("@5.18.16"):
            # The agen5 dependency stamps require the AutoGen tools being built.
            args.append("--disable-dependency-tracking")

        if spec.satisfies("+xml"):
            args.append(f"--with-libxml2={spec['libxml2'].prefix}")
        else:
            args.append("--without-libxml2")

        return args
