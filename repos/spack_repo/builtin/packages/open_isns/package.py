# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems import autotools, meson
from spack_repo.builtin.build_systems.autotools import AutotoolsPackage
from spack_repo.builtin.build_systems.meson import MesonPackage

from spack.package import *


class OpenIsns(AutotoolsPackage, MesonPackage):
    """This is the iSNS server, supporting persistent storage
    of registrations in a file based database."""

    homepage = "https://github.com/open-iscsi/open-isns"
    url = "https://github.com/open-iscsi/open-isns/archive/v0.100.tar.gz"

    maintainers("robertexternbrink")

    license("LGPL-2.1-or-later")

    version("0.103", sha256="47499f3ce87a832840884dcf3eedbec8c039f472fe921a5378e3b206a3fc1a32")
    version("0.100", sha256="b011edbb0f31690aaca902a8ecf4e1f17b01d6c9e9afc51909d26b0993b4328f")
    version("0.99", sha256="a8febecf888d5a38abfa2fcb290194d993b1a7f5bea0cb61f5cf2e9f9e5273c2")
    version("0.98", sha256="c5cbd161e51fb993728c04e56d3da693b73eb3f4e81d17f66eb5b7653c29e8eb")
    version("0.97", sha256="c1c9ae740172e55a1ff33bc22151ec3d916562bf5d60c8420cd64496343683a9")
    version("0.96", sha256="487fd0d87826423ea99dc159826d0b654a5da016ed670d4395a77bfa4f62e2ec")

    build_system(
        conditional("autotools", when="@:0.102"),
        conditional("meson", when="@0.103:"),
        default="meson",
    )

    depends_on("c", type="build")
    with when("build_system=meson"):
        depends_on("meson@0.54:", type="build")
        depends_on("openssl")

    @when("@=0.103 build_system=meson")
    def patch(self):
        filter_file(
            "install_dir: '/var/lib',",
            "install_dir: get_option('localstatedir') / 'lib',",
            "meson.build",
            string=True,
        )
        filter_file("/var/lib/isns", str(self.prefix.var.lib.isns), "etc/isnsd.conf", string=True)


class MesonBuilder(meson.MesonBuilder):
    def meson_args(self):
        return [
            f"-Dlocalstatedir={self.prefix.var}",
            f"-Dsystemddir={self.prefix.lib.systemd}",
        ]


class AutotoolsBuilder(autotools.AutotoolsBuilder):
    def configure_args(self):
        return ["--enable-shared"]

    def install(self, pkg, spec, prefix):
        install_args = [f"etcdir={prefix.etc}", f"vardir={prefix.var}"]
        with working_dir(self.build_directory):
            make("install", *install_args)
            make("install_hdrs", *install_args)
            make("install_lib", *install_args)
