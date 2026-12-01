# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class Smartmontools(AutotoolsPackage):
    """S.M.A.R.T. utility toolset."""

    homepage = "https://smartmontools.sourceforge.net"
    url = "https://nchc.dl.sourceforge.net/project/smartmontools/smartmontools/6.6/smartmontools-6.6.tar.gz"

    maintainers("robertexternbrink")

    license("GPL-2.0-or-later")

    version(
        "7.5",
        sha256="690b83ca331378da9ea0d9d61008c4b22dde391387b9bbad7f29387f2595f76e",
        url="https://github.com/smartmontools/smartmontools/releases/download/RELEASE_7_5/smartmontools-7.5.tar.gz",
    )
    version("6.6", sha256="51f43d0fb064fccaf823bbe68cf0d317d0895ff895aa353b3339a3b316a53054")

    depends_on("c", type="build")  # generated
    depends_on("cxx", type="build")  # generated
    depends_on("pkgconfig", type="build", when="@7.5:")

    def setup_run_environment(self, env: EnvironmentModifications) -> None:
        env.prepend_path("PATH", self.prefix.sbin)
        env.prepend_path("LD_LIBRARY_PATH", self.prefix.usr.lib)
