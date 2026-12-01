# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

import os

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class Rsyslog(AutotoolsPackage):
    """The rocket-fast Syslog Server."""

    homepage = "https://www.rsyslog.com/"
    url = "https://github.com/rsyslog/rsyslog/archive/refs/tags/v8.2006.0.tar.gz"

    maintainers("robertexternbrink")

    license("Apache-2.0 AND GPL-3.0-or-later AND LGPL-3.0-or-later", checked_by="tgamblin")

    version(
        "8.2610.0",
        sha256="7bdf95e81ea6c0ee5d586342d57d2a6e395b089fb3c67318a0dc555816de404b",
        url="https://github.com/rsyslog/rsyslog/releases/download/v8.2610.0/rsyslog-8.2610.0.tar.gz",
    )
    version(
        "8.2410.0",
        sha256="0e4e6fcb1d72a1cb65438d85dd2bbf37a8f82115d7e271788535d1e7fbcf6838",
        deprecated=True,
    )

    depends_on("c", type="build")  # generated

    depends_on("autoconf", type="build")
    depends_on("automake", type="build")
    depends_on("libtool", type="build")
    depends_on("m4", type="build")
    depends_on("pkgconfig", type="build")
    depends_on("libestr")
    depends_on("libfastjson")
    depends_on("libfastjson@0.99.9:", when="@8.2602:")
    depends_on("libyaml", when="@8.2606:")
    depends_on("protobuf-c@1.0:", when="@8.2602:", type=("build", "link"))
    depends_on("snappy", when="@8.2602:")
    depends_on("zlib-api")
    depends_on("uuid")
    depends_on("libgcrypt")
    depends_on("curl")
    depends_on("byacc", type="build")
    depends_on("flex", type="build")

    def setup_run_environment(self, env: EnvironmentModifications) -> None:
        env.prepend_path("PATH", self.prefix.sbin)

    def autoreconf(self, spec, prefix):
        if not os.path.isfile("configure"):
            Executable("./autogen.sh")()

    def configure_args(self):
        return [f"--with-systemdsystemunitdir={self.prefix.lib.systemd.system}"]
