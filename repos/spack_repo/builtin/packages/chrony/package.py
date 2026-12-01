# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class Chrony(AutotoolsPackage):
    """chrony is a versatile implementation of the Network Time
    Protocol (NTP). It can synchronise the system clock with NTP
    servers, reference clocks(e.g. GPS receiver), and manual
    input using wristwatch and keyboard."""

    homepage = "https://chrony-project.org/"
    url = "https://github.com/mlichvar/chrony/archive/3.5.1.tar.gz"

    maintainers("robertexternbrink")

    license("GPL-2.0-or-later")

    version(
        "4.9",
        sha256="4924c6f530105bcd5b9e9e33c48a2ae1bfd889222c8480bc41601110efc864d0",
        url="https://chrony-project.org/releases/chrony-4.9.tar.gz",
    )
    version("3.5.1", sha256="881085b944a14853402e1c5cff4de5d815ff104ec6e12eea51c12e42f32f71bd")
    with default_args(deprecated=True):
        version("3.5", sha256="145a270fe4df42931f175e37dd3771a7e714122ae361921a4b93082e648a08c5")
        version("3.4", sha256="85fbe433f5a3ee961a20c47a72367760b074448587a9e2d3a6788a95750ed77e")
        version("3.3", sha256="0dd7323b5ed9e3208236c1b39fcabf2ad03469fa07ac516ba9c682206133f66d")

    depends_on("c", type="build")  # generated

    depends_on("ruby-asciidoctor")
    depends_on("bison", type="build")

    def configure_args(self):
        if self.spec.satisfies("@4.9:"):
            return [
                f"--sysconfdir={self.prefix.etc}",
                f"--chronyvardir={self.prefix.var.lib.chrony}",
            ]
        return []

    def setup_run_environment(self, env: EnvironmentModifications) -> None:
        env.prepend_path("PATH", self.prefix.sbin)
