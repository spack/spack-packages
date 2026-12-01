# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class Debugedit(AutotoolsPackage):
    """
    Debugedit is a set of libraries and programs for creating and editing
    debuginfo. It allows you to get build-ids and rewrite DWARF source paths.
    Debugedit was originally part of the rpm project, and now exists
    as its own separate project and is maintained by RedHat.
    """

    homepage = "https://www.sourceware.org/debugedit/"
    git = "git://sourceware.org/git/debugedit.git"
    url = "https://sourceware.org/ftp/debugedit/0.2/debugedit-0.2.tar.xz"

    maintainers("robertexternbrink")

    license("LGPL-2.1-or-later")

    version("develop", branch="main")
    version(
        "5.4",
        sha256="00e1d74d31df9012913975b76ab0d864f0e2569d29e31271317161187803813a",
        url="https://sourceware.org/pub/debugedit/5.4/debugedit-5.4.tar.xz",
    )
    version("0.2", sha256="b78258240bb7ec5bbff109495092dcc111aa0393f135f2d2a4b43887ba26a942")

    depends_on("c", type="build")  # generated

    depends_on("help2man", type="build")
    depends_on("pkgconfig", type="build")
    depends_on("autoconf", type="build")
    depends_on("automake", type="build")
    depends_on("libtool", type="build")
    depends_on("elfutils")  # requires libdw
    depends_on("libiberty", when="@:0.2")
    depends_on("xxhash@0.8.0:", when="@5.1:")
    depends_on("binutils", type=("build", "run"), when="@5.2:")

    with when("@5.3:"):
        depends_on("cxx", type="build")
        depends_on("elfutils+exeprefix")
        depends_on("cpio", type=("build", "run"))
        depends_on("xz", type=("build", "run"))
        depends_on("gdb", type=("build", "run"))
        depends_on("dwz", type=("build", "run"))

    def build(self, spec, prefix):
        if spec.satisfies("@:0.2"):
            libiberty = spec["libiberty"].prefix.include.libiberty
            make("CPPFLAGS=-I%s" % libiberty)
        else:
            make()
