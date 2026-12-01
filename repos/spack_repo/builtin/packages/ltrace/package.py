# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class Ltrace(AutotoolsPackage):
    """Ltrace intercepts and records dynamic library calls which are called
    by an executed process and the signals received by that process. It
    can also intercept and print the system calls executed by the program."""

    homepage = "https://www.ltrace.org"
    url = "https://www.ltrace.org/ltrace_0.7.3.orig.tar.bz2"

    maintainers("robertexternbrink")

    license("GPL-2.0-or-later")

    version(
        "0.8.1",
        sha256="11c85a1353fcf2b5438b19d0ccc2d376c96656ce6f11cf9537e3a92b84392c58",
        url="https://gitlab.com/cespedes/ltrace/-/archive/0.8.1/ltrace-0.8.1.tar.gz",
    )
    version("0.7.3", sha256="0e6f8c077471b544c06def7192d983861ad2f8688dd5504beae62f0c5f5b9503")

    depends_on("c", type="build")  # generated
    depends_on("cxx", type="build")  # generated

    conflicts("platform=darwin", msg="ltrace runs only on Linux.")

    depends_on("elf", type="link")
    depends_on("autoconf", type="build", when="@0.8.1:")
    depends_on("automake", type="build", when="@0.8.1:")
    depends_on("libtool", type="build", when="@0.8.1:")

    patch("ltrace-0.8.1-system-extensions.patch", when="@=0.8.1")

    @run_before("autoreconf", when="@0.8.1:")
    def create_autoreconf_directories(self):
        source = self.stage.source_path
        mkdirp(join_path(source, "config", "autoconf"))
        mkdirp(join_path(source, "config", "m4"))

    def configure_args(self):
        # Disable -Werror since some functions used by ltrace
        # have been deprecated in recent version of glibc
        return ["--disable-werror"]
