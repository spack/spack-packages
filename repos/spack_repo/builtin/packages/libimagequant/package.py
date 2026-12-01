# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems import cargo, makefile

from spack.package import *


class Libimagequant(cargo.CargoPackage, makefile.MakefilePackage):
    """Small, portable library for high-quality conversion of RGBA images to
    8-bit indexed-color (palette) images.
    """

    homepage = "https://pngquant.org/lib/"
    url = "https://github.com/ImageOptim/libimagequant/archive/2.12.6.tar.gz"

    maintainers("robertexternbrink")

    license("GPL-3.0-or-later")

    version(
        "4.4.1",
        sha256="2464a3e922b5a220b633d674062b82f0670114f8f3dd30d1935a621c95965f1b",
    )
    version("2.12.6", sha256="b34964512c0dbe550c5f1b394c246c42a988cd73b71a76c5838aa2b4a96e43a0")

    build_system("cargo", "makefile", default="cargo")
    requires("build_system=cargo", when="@4:")
    requires("build_system=makefile", when="@:2")

    depends_on("c", type="build")
    depends_on("cargo-c", when="@4:", type="build")
    depends_on("rust@1.75:", when="@4:", type="build")

    patch("cargo-lock.patch", when="@=4.4.1")

    def edit(self, spec, prefix):
        configure("--prefix=" + prefix)


class CargoBuilder(cargo.CargoBuilder):
    phases = ("install",)

    @property
    def build_directory(self):
        return join_path(self.pkg.stage.source_path, "imagequant-sys")

    @property
    def check_args(self):
        return ["--locked"]

    def install(self, pkg, spec, prefix):
        with working_dir(self.build_directory):
            pkg.module.cargo(
                "cinstall",
                "--locked",
                "--release",
                "--jobs",
                str(pkg.module.make_jobs),
                "--prefix",
                prefix,
                "--libdir",
                prefix.lib,
            )
