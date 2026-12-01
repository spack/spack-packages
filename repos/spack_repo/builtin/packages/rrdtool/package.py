# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class Rrdtool(AutotoolsPackage):
    """RA tool for data logging and analysis."""

    homepage = "https://oss.oetiker.ch/rrdtool"
    url = "https://oss.oetiker.ch/rrdtool/pub/rrdtool-1.7.0.tar.gz"

    maintainers("robertexternbrink")

    license("GPL-2.0-or-later")

    version(
        "1.11.0",
        sha256="24c345b5c077c1b2b2fcbc1a364f1da051650fb6743ad5213096adc04c862ed4",
        url="https://github.com/oetiker/rrdtool-1.x/releases/download/v1.11.0/rrdtool-1.11.0.tar.gz",
    )
    version("1.7.2", sha256="a199faeb7eff7cafc46fac253e682d833d08932f3db93a550a4a5af180ca58db")
    version("1.7.1", sha256="989b778eda6967aa5192c73abafe43e7b10e6100776971a7e79d249942781aae")
    version("1.7.0", sha256="f97d348935b91780f2cd80399719e20c0b91f0a23537c0a85f9ff306d4c5526b")

    depends_on("c", type="build", when="@1.11:")
    depends_on("pkgconfig", type="build", when="@1.11:")
    depends_on("groff", type="build", when="@1.11:")
    depends_on("diffutils", type="build", when="@1.11:")
    depends_on("gettext", type="link", when="@1.11:")

    depends_on("libxml2")
    depends_on("pango")
    depends_on("lua@5.3.0:5.3.5")
    depends_on("perl-extutils-makemaker")

    @run_before("configure", when="@=1.11.0")
    def link_cli_with_libintl(self):
        if "intl" in self.spec["gettext"].libs.names:
            # Configure resets LIBS; the CLI needs libintl after its objects.
            for template in ("Makefile.am", "Makefile.in"):
                filter_file(
                    r"^rrdtool_LDADD[ \t]*=[ \t]*librrd\.la$",
                    "rrdtool_LDADD = librrd.la -lintl",
                    join_path("src", template),
                )

    def configure_args(self):
        return [f"--with-systemdsystemunitdir={self.prefix.lib.systemd.system}"]

    def flag_handler(self, name, flags):
        if (
            self.spec.satisfies("@:1.10")
            and name == "ldlibs"
            and "intl" in self.spec["gettext"].libs.names
        ):
            flags.append("-lintl")
        return self.build_system_flags(name, flags)
