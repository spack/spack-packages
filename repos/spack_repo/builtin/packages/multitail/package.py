# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack_repo.builtin.build_systems.makefile import MakefilePackage

from spack.package import *


class Multitail(CMakePackage, MakefilePackage):
    """MultiTail allows you to monitor logfiles and command output
    in multiple windows in a terminal, colorize, filter and merge."""

    homepage = "https://www.vanheusden.com/multitail/index.php"
    url = "https://www.vanheusden.com/multitail/multitail-6.4.2.tgz"

    maintainers("robertexternbrink")

    license("Apache-2.0", when="@:6.4.2")
    license("MIT", when="@7.1.6:")

    build_system(
        conditional("cmake", when="@7.1.6:"),
        conditional("makefile", when="@:6.4.2"),
        default="cmake",
    )

    version(
        "7.1.6",
        sha256="bf614c53c212238bccc86bb7ab220b6b11f3997c1900a5767df4b1a79885f421",
        url="https://github.com/folkertvanheusden/multitail/archive/refs/tags/7.1.6.tar.gz",
    )
    version("6.4.2", sha256="af1d5458a78ad3b747c5eeb135b19bdca281ce414cefdc6ea0cff6d913caa1fd")

    depends_on("ncurses")
    depends_on("c", type="build", when="build_system=cmake")
    depends_on("cmake@3.14:", type="build", when="build_system=cmake")

    @when("@=7.1.6")
    def patch(self):
        filter_file("VERSION=7.1.5", "VERSION=7.1.6", "version", string=True)
        filter_file(" RENAME multitail.conf.new", "", "CMakeLists.txt", string=True)

    def cmake_args(self):
        return [self.define("USE_CPPCHECK", False)]

    # It's counterintuitive, but use DESTDIR for the install because
    # the Makefile doesn't consistently use PREFIX with the things
    # it's installing...
    @property
    def install_targets(self):
        targets = []
        targets.append("PREFIX=")
        targets.append("DESTDIR={0}".format(self.prefix))
        targets.append("install")
        return targets

    def edit(self, spec, prefix):
        makefile = FileFilter("Makefile")

        nc_include_flags = spec["ncurses"].headers.include_flags
        nc_ld_flags = spec["ncurses"].libs.ld_flags
        makefile.filter(r"CFLAGS\+=", "CFLAGS+={0} ".format(nc_include_flags))
        makefile.filter(r"LDFLAGS\+=", "LDFLAGS+={0} ".format(nc_ld_flags))

        # Copy the conf file directly into place (don't worry about
        # overwriting an existing file...)
        kwargs = {"ignore_absent": False, "backup": False, "string": True}
        makefile.filter(
            r"cp multitail.conf $(CONFIG_FILE).new", "cp multitail.conf $(CONFIG_FILE)", **kwargs
        )
