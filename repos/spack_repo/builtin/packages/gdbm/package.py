# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

import os

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage
from spack_repo.builtin.build_systems.gnu import GNUMirrorPackage

from spack.package import *


class Gdbm(AutotoolsPackage, GNUMirrorPackage):
    """GNU dbm (or GDBM, for short) is a library of database functions
    that use extensible hashing and work similar to the standard UNIX dbm.
    These routines are provided to a programmer needing to create and
    manipulate a hashed database."""

    homepage = "https://www.gnu.org.ua/software/gdbm/gdbm.html"
    gnu_mirror_path = "gdbm/gdbm-1.13.tar.gz"

    license("GPL-3.0-or-later")

    version("1.26", sha256="6a24504a14de4a744103dcb936be976df6fbe88ccff26065e54c1c47946f4a5e")
    version("1.25", sha256="d02db3c5926ed877f8817b81cd1f92f53ef74ca8c6db543fbba0271b34f393ec")
    version("1.24", sha256="695e9827fdf763513f133910bc7e6cfdb9187943a4fec943e57449723d2b8dbf")
    version("1.23", sha256="74b1081d21fff13ae4bd7c16e5d6e504a4c26f7cde1dca0d963a484174bbcacd")
    version("1.22", sha256="f366c823a6724af313b6bbe975b2809f9a157e5f6a43612a72949138d161d762")
    version("1.21", sha256="b0b7dbdefd798de7ddccdd8edf6693a30494f7789777838042991ef107339cc2")
    version("1.20", sha256="3aeac05648b3482a10a2da986b9f3a380a29ad650be80b9817a435fb8114a292")
    version("1.19", sha256="37ed12214122b972e18a0d94995039e57748191939ef74115b1d41d8811364bc")
    version("1.18.1", sha256="86e613527e5dba544e73208f42b78b7c022d4fa5a6d5498bf18c8d6f745b91dc")
    version("1.14.1", sha256="cdceff00ffe014495bed3aed71c7910aa88bf29379f795abc0f46d4ee5f8bc5f")
    version("1.13", sha256="9d252cbd7d793f7b12bcceaddda98d257c14f4d1890d851c386c37207000a253")
    version("1.12", sha256="d97b2166ee867fd6ca5c022efee80702d6f30dd66af0e03ed092285c3af9bcea")
    version("1.11", sha256="8d912f44f05d0b15a4a5d96a76f852e905d051bb88022fcdfd98b43be093e3c3")
    version("1.10", sha256="23f8134c5b94bbfb06d756a6b78f074fba6e6028cf2fe01341d40b26db773441")
    version("1.9.1", sha256="6025852637772b0699f2294b5f14fd4a084bca3c8161d29d64d1f30d6d1a9aed")
    version("1.9", sha256="f85324d7de3777db167581fd5d3493d2daa3e85e195a8ae9afc05b34551b6e57")

    depends_on("c", type="build")  # generated

    depends_on("readline")

    # Fix nanosleep build error: https://cgit.git.savannah.gnu.org/cgit/gdbm.git/commit/?id=ed0a865345681982ea02c6159c0f3d7702c928a1
    patch(
        "https://git.savannah.gnu.org/cgit/gdbm.git/rawdiff/?id=ed0a865345681982ea02c6159c0f3d7702c928a1",
        sha256="cdba23a8da0bbdf91921247d226f9ca13e2a1c9541434f7a9132ba39346762ad",
        when="@1.25 platform=darwin",
    )

    patch("macOS.patch", when="@1.21 platform=darwin")
    patch("gdbm.patch", when="@:1.18 %gcc@10:")
    patch("gdbm.patch", when="@:1.18 %clang@11:")
    patch("gdbm.patch", when="@:1.18 %cce@11:")
    patch("gdbm.patch", when="@:1.18 %aocc@2:")
    patch("gdbm.patch", when="@:1.18 %oneapi")
    patch("gdbm.patch", when="@:1.18 %arm@21:")

    def flag_handler(self, name, flags):
        if name == "cflags":
            # See https://src.fedoraproject.org/rpms/gdbm/blob/44ea7380c69b1c139fe385bc1c5940070b36c626/f/gdbm.spec#_62
            if self.spec.satisfies("@:1.24 %gcc@15:"):
                flags.append("-std=gnu11")

        return (flags, None, None)

    # The 1.26 tarball ships mismatched autotools timestamps: generated files
    # (configure, aclocal.m4, Makefile.in) can look older than their inputs
    # (configure.ac, Makefile.am), so make re-runs autoconf/automake and fails
    # when the versions it was generated with are missing. autoconf and automake
    # cannot be build dependencies: perl depends on gdbm, and they depend on perl.
    @run_before("configure", when="@1.26")
    def stamp_autotools_order(self):
        """Give the generated files strictly increasing mtimes in dependency
        order: aclocal.m4 is generated from configure.ac, configure and *.in from
        both. Touching everything to "now" is not enough, as it leaves the order
        of aclocal.m4 and configure to readdir()."""
        base = os.path.getmtime(self.stage.source_path) - 100.0
        inputs = []
        generated = {}
        for root, _, files in os.walk(self.stage.source_path):
            for f in files:
                path = os.path.join(root, f)
                if f == "aclocal.m4":
                    generated[path] = base + 10.0
                elif f == "configure" or f.endswith(".in"):
                    generated[path] = base + 20.0
                elif f.endswith((".ac", ".am", ".m4")):
                    inputs.append(path)
        for path in inputs:
            os.utime(path, (base, base))
        for path, when in generated.items():
            os.utime(path, (when, when))

    def configure_args(self):
        # GDBM uses some non-standard GNU extensions,
        # enabled with -D_GNU_SOURCE.  See:
        #   https://patchwork.ozlabs.org/patch/771300/
        #   https://stackoverflow.com/questions/5582211
        #   https://www.gnu.org/software/automake/manual/html_node/Flag-Variables-Ordering.html
        return ["--enable-libgdbm-compat", "CPPFLAGS=-D_GNU_SOURCE"]
