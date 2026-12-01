# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class Ncftp(AutotoolsPackage):
    """NcFTP Client is a set of application programs implementing the
    File Transfer Protocol."""

    homepage = "https://www.ncftp.com/"
    url = "ftp://ftp.ncftp.com/ncftp/ncftp-3.2.6-src.tar.gz"

    maintainers("robertexternbrink")

    license("ClArtistic")

    version("3.3.0", sha256="7920f884c2adafc82c8e41c46d6f3d22698785c7b3f56f5677a8d5c866396386")
    version("3.2.7", sha256="dbde0d3b4d28ba3a445621e10deaee57a6ba3ced277cc9dbce4052bcddf6cb2a")
    version("3.2.6", sha256="129e5954850290da98af012559e6743de193de0012e972ff939df9b604f81c23")

    depends_on("c", when="@3.3.0:", type="build")
    depends_on("diffutils", type="build")
    depends_on("ncurses")
    depends_on("perl", type="build")

    def url_for_version(self, version):
        url = "https://www.ncftp.com/public_ftp/ncftp/{}-src.tar.gz"
        if version < Version("3.3.0"):
            return url.format(f"older_versions/ncftp-{version}")
        else:
            return url.format(f"ncftp-{version}")

    def setup_build_environment(self, env: EnvironmentModifications) -> None:
        if self.spec.satisfies("%gcc@10:"):
            # https://bugs.gentoo.org/722550
            env.set("CFLAGS", "-fcommon")

    @run_before("configure")
    def link_split_terminfo(self):
        if self.spec.satisfies("@3.3.0 ^ncurses+termlib"):
            filter_file(
                'for LIBCURSES in "-lncursesw" "-lncurses"',
                'for LIBCURSES in "-lncursesw -ltinfow" "-lncurses -ltinfo"',
                "configure",
                string=True,
            )
