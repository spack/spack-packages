# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class Quota(AutotoolsPackage):
    """Linux Diskquota system as part of the Linux kernel."""

    homepage = "https://sourceforge.net/projects/linuxquota/"
    url = (
        "https://udomain.dl.sourceforge.net/project/linuxquota/quota-tools/4.05/quota-4.05.tar.gz"
    )

    maintainers("robertexternbrink")

    version(
        "4.11",
        sha256="0a51b8f920254d8e83c34a4c3082b7d241f5d6fd65188afadf29859d5223ef78",
        url="https://downloads.sourceforge.net/project/linuxquota/quota-tools/4.11/quota-4.11.tar.gz",
    )
    version("4.05", sha256="ef3b5b5d1014ed1344b46c1826145e20cbef8db967b522403c9a060761cf7ab9")

    depends_on("c", type="build")  # generated

    with when("@4.11:"):
        depends_on("pkgconfig", type="build")
        depends_on("gettext", type="build")
        depends_on("dbus")
        # quotacheck uses PIE and links the static ext2fs archive.
        depends_on("e2fsprogs cflags=-fPIC")
        depends_on("libnl@3.1:")
        depends_on("libtirpc")
        depends_on("rpcsvc-proto", type="build")

    # The static ext2fs library uses pthread, which its pkg-config file omits.
    patch("quotacheck-pthread.patch", when="@=4.11 platform=linux")

    def configure_args(self):
        if self.spec.satisfies("@4.11:"):
            return ["--enable-ext2direct", "--enable-netlink", "--enable-rpc"]
        return []

    def setup_run_environment(self, env: EnvironmentModifications) -> None:
        env.prepend_path("PATH", self.prefix.sbin)
