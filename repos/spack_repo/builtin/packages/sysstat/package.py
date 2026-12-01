# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class Sysstat(AutotoolsPackage):
    """The sysstat package contains various utilities, common to many
    commercial Unixes, to monitor system performance and usage activity
    Sysstat also contains tools you can schedule via cron or systemd to
    collect and historize performance and activity data."""

    homepage = "https://github.com/sysstat"
    url = "https://github.com/sysstat/sysstat/archive/v12.1.6.tar.gz"

    maintainers("robertexternbrink")

    license("GPL-2.0-or-later")

    version("12.8.1", sha256="d118a925f53633dbb7cbbefa1ea6a0cdcb1d961ee45617fa2179aa4119c33a40")
    version("12.7.6", sha256="dc77a08871f8e8813448ea31048833d4acbab7276dd9a456cd2526c008bd5301")

    depends_on("c", type="build")  # generated

    depends_on("pkgconfig", type="build")
    depends_on("gettext")
    depends_on("lm-sensors")

    def setup_build_environment(self, env: EnvironmentModifications) -> None:
        env.append_flags("rcdir", self.spec.prefix.etc)
        env.append_flags("sa_dir", self.spec.prefix.log.sa)
        env.append_flags("conf_dir", self.spec.prefix.etc.sysconfig)

    def configure_args(self):
        args = ["--disable-pcp", "--disable-file-attr"]
        if self.spec.satisfies("@12.8.0:"):
            args.append("--disable-automated-sar-reporting")
        return args
