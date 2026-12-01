# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class Cracklib(AutotoolsPackage):
    """CrackLib tests passwords to determine whether they match certain
    security-oriented characteristics, with the purpose of stopping users
    from choosing passwords that are easy to guess."""

    homepage = "https://github.com/cracklib/cracklib"
    url = "https://github.com/cracklib/cracklib/archive/v2.9.7.tar.gz"

    maintainers("robertexternbrink")

    license("LGPL-2.1-or-later")

    version(
        "2.10.4",
        sha256="503573391cfea3e1fca0b7ea0011c887f87f49cf2a97db9a54f92094e604b82b",
        url="https://github.com/cracklib/cracklib/releases/download/v2.10.4/cracklib-2.10.4.tar.xz",
    )
    version("2.9.11", sha256="23837f80d65bf67e2679cd246d810c8851630860f27620205b957b3b5f88ee88")
    version("2.9.9", sha256="0a3fd72163512088c6f2add0f6cd6e34954ca0fa3f333ff9cced478b04e73ce1")
    version("2.9.7", sha256="ff4e6c3f86494c93719f5e4186e2c3ea9e265f41972ec21f7b87852aced704e6")
    version("2.9.6", sha256="7cd2c01365f199c466b490ad2585beccbe0108ccd606c1bcc6c1e52800e627fe")
    version("2.9.5", sha256="b3fcf3fba2f4566f8eb2b79502d1a66198a71c557d2ab1011c78001489f0fe26")

    depends_on("c", type="build")  # generated

    depends_on("python", type=("build", "run"))
    depends_on("python@3.6:", when="@2.10.4:", type=("build", "run"))
    depends_on("gettext")
    depends_on("gettext@0.19.8:", when="@2.10.3:")
    depends_on("fmt")
    depends_on("zlib-api")

    @property
    def configure_directory(self):
        if self.spec.satisfies("@:2.9"):
            return join_path(self.stage.source_path, "src")
        return self.stage.source_path

    @when("@:2.9")
    def autoreconf(self, spec, prefix):
        with working_dir("src"):
            sh = which("sh", required=True)
            sh("./autogen.sh")

    def setup_run_environment(self, env: EnvironmentModifications) -> None:
        env.prepend_path("PATH", self.prefix.sbin)
