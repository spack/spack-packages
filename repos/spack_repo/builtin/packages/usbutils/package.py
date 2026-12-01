# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage
from spack_repo.builtin.build_systems.meson import MesonPackage

from spack.package import *


class Usbutils(AutotoolsPackage, MesonPackage):
    """This is a collection of USB tools for use on Linux and BSD systems
    to query what type of USB devices are connected to the system."""

    homepage = "http://www.linux-usb.org/"
    url = "https://github.com/gregkh/usbutils/archive/v012.tar.gz"

    maintainers("robertexternbrink")

    license("GPL-2.0-or-later")

    build_system(
        conditional("autotools", when="@:017"),
        conditional("meson", when="@018:"),
        default="meson",
    )

    version(
        "020",
        sha256="20287d68fcd9ebb50a05ba0645a4af7583bd8dfc7307215ba121e4bc6d057aa1",
        url="https://cdn.kernel.org/pub/linux/utils/usb/usbutils/usbutils-020.tar.xz",
    )
    version("012", sha256="3f06028134aebd6bb36477019468d7bca2c0014f0f18b9441b7920b7cec7b210")
    version("011", sha256="9cf6e8c3030efc6abbb3c12de4da49816e0d6c6429f43fa3afb874cf72c2c869")
    version("010", sha256="e32f3debe6c1308bb9aa9a92c3d86f8565a6f6cf7711bccb07b0f83bf530717d")

    depends_on("c", type="build")  # generated

    with when("build_system=autotools"):
        depends_on("autoconf", type="build")
        depends_on("automake", type="build")
        depends_on("libtool", type="build")
        depends_on("m4", type="build")
        depends_on("libusb")

    with when("build_system=meson"):
        depends_on("meson@0.60:", type="build")
        depends_on("libusb@1.0.22:")
        depends_on("systemd@196:")
        depends_on("hwdata", type="run")
        depends_on("python", type="run")

    @when("build_system=meson")
    def patch(self):
        python = self.spec["python"].prefix.bin.python3
        usb_ids = join_path(self.spec["hwdata"].prefix.share.hwdata, "usb.ids")
        filter_file("#!/usr/bin/python3", f"#!{python}", "lsusb.py", string=True)
        filter_file('"/usr/share/hwdata/usb.ids"', repr(usb_ids), "lsusb.py", string=True)

    @when("build_system=meson")
    def setup_build_environment(self, env):
        # systemd uses DESTDIR and leaves root-relative paths in libudev.pc.
        systemd = self.spec["systemd"].prefix
        pc_dir = join_path(self.stage.path, "pkgconfig")
        mkdirp(pc_dir)
        install(join_path(systemd.lib.pkgconfig, "libudev.pc"), pc_dir)
        udev_pc = join_path(pc_dir, "libudev.pc")
        filter_file(r"^libdir=/lib$", f"libdir={systemd.lib}", udev_pc)
        filter_file(r"^includedir=/include$", f"includedir={systemd.include}", udev_pc)
        env.prepend_path("PKG_CONFIG_PATH", pc_dir)
