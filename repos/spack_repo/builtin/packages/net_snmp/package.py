# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class NetSnmp(AutotoolsPackage):
    """A SNMP application library, tools and daemon."""

    homepage = "http://www.net-snmp.org/"
    url = "https://sourceforge.net/projects/net-snmp/files/net-snmp/5.9.1/net-snmp-5.9.1.tar.gz/download"

    maintainers("robertexternbrink")

    license("Net-SNMP")

    version(
        "5.9.5.2",
        sha256="16707719f833184a4b72835dac359ae188123b06b5e42817c00790d7dc1384bf",
        url="https://downloads.sourceforge.net/project/net-snmp/net-snmp/5.9.5.2/net-snmp-5.9.5.2.tar.gz",
    )
    with default_args(deprecated=True):
        version("5.9.4", sha256="8b4de01391e74e3c7014beb43961a2d6d6fa03acc34280b9585f4930745b0544")
        version("5.9.1", sha256="eb7fd4a44de6cddbffd9a92a85ad1309e5c1054fb9d5a7dd93079c8953f48c3f")
        version("5.9", sha256="04303a66f85d6d8b16d3cc53bde50428877c82ab524e17591dfceaeb94df6071")

    depends_on("c", type="build")

    depends_on("perl-extutils-makemaker")
    depends_on("ncurses")
    depends_on("ncurses+termlib", when="@5.9.5.2")
    depends_on("openssl@:3", when="@5.9.5.2")
    extends("perl", when="@5.9.5.2", type=("build", "link", "run"))

    def configure_args(self):
        args = ["--with-defaults"]
        if self.spec.satisfies("@5.9.5.2"):
            ncurses_lib = self.spec["ncurses"].prefix.lib
            args.extend(
                [
                    f"LIBS=-L{ncurses_lib} -ltinfo",
                    f"--with-openssl={self.spec['openssl'].prefix}",
                    f"--with-perl-modules=INSTALL_BASE={self.prefix} CC={spack_cc} LD={spack_cc}",
                ]
            )
        else:
            args.append("LIBS=-ltinfo")
        return args

    def install(self, spec, prefix):
        make("install", parallel=False)
