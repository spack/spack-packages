# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.makefile import MakefilePackage

from spack.package import *


class Xfsdump(MakefilePackage):
    """XFS Dump Tools."""

    homepage = "https://github.com/pcacjr/xfsdump"
    url = "https://github.com/pcacjr/xfsdump/archive/v3.1.6.tar.gz"

    maintainers("robertexternbrink")

    version(
        "3.3.0",
        sha256="9ca3e91055945f8a70bd4d465d5464f631630c65462896eda479d7371fd61db7",
        url="https://cdn.kernel.org/pub/linux/utils/fs/xfs/xfsdump/xfsdump-3.3.0.tar.xz",
    )
    version("3.1.6", sha256="bbf659758107cad9b41cf3001df121e6428485b341109a1f1a952fd477a7010b")
    version("3.1.5", sha256="ba5bb91413ccb5a0eaffaa84f242baa08520a09f7b990b28bbd0d33a4390f7b6")
    version("3.1.4", sha256="a75d5c7dabd3dd4184008efcfd30d0c96b6ab318edaad9659ce180dfb9652b01")

    depends_on("c", type="build")  # generated

    depends_on("gettext")
    depends_on("autoconf", type="build")
    depends_on("automake", type="build")
    depends_on("libtool", type="build")
    depends_on("m4", type="build")
    depends_on("util-linux")
    depends_on("attr")
    depends_on("xfsprogs@:4.20.0", when="@:3.1.8")
    depends_on("xfsprogs", when="@3.1.9:")
    depends_on("diffutils", when="@3.3:", type="build")
    depends_on("ncurses", when="@3.3:")
    depends_on("uuid", when="@3.3:")

    def setup_build_environment(self, env: EnvironmentModifications) -> None:
        if self.spec.satisfies("@3.3:"):
            env.set("LOCAL_CONFIGURE_OPTIONS", f"--prefix={self.prefix}")
            env.set("MAKE", self.spec["gmake"].prefix.bin.make)

    def flag_handler(self, name, flags):
        if name == "ldlibs":
            if "intl" in self.spec["gettext"].libs.names:
                flags.append("-lintl")
            if self.spec.satisfies("@3.3:"):
                return inject_flags(name, flags)
        return env_flags(name, flags)

    def build(self, spec, prefix):
        make(
            "prefix={0}".format(self.prefix),
            "MSGFMT={0}".format(self.spec["gettext"].prefix.bin.msgfmt),
            "MSGMERGE={0}".format(self.spec["gettext"].prefix.bin.msgmerge),
            "XGETTEXT={0}".format(self.spec["gettext"].prefix.bin.xgettext),
        )

    def install(self, spec, prefix):
        make(
            "prefix={0}".format(self.prefix),
            "MSGFMT={0}".format(self.spec["gettext"].prefix.bin.msgfmt),
            "MSGMERGE={0}".format(self.spec["gettext"].prefix.bin.msgmerge),
            "XGETTEXT={0}".format(self.spec["gettext"].prefix.bin.xgettext),
            "install",
        )

    def setup_run_environment(self, env: EnvironmentModifications) -> None:
        env.prepend_path("PATH", self.prefix.sbin)
