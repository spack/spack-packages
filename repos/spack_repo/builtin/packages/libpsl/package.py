# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class Libpsl(AutotoolsPackage):
    """libpsl - C library to handle the Public Suffix List."""

    homepage = "https://github.com/rockdaboot/libpsl"
    url = "https://github.com/rockdaboot/libpsl/releases/download/0.21.2/libpsl-0.21.2.tar.gz"
    list_url = "https://github.com/rockdaboot/libpsl/tags"

    license("MIT")

    version("0.21.5", sha256="1dcc9ceae8b128f3c0b3f654decd0e1e891afc6ff81098f227ef260449dae208")
    version("0.21.2", sha256="e35991b6e17001afa2c0ca3b10c357650602b92596209b7492802f3768a6285f")
    version("0.20.2", sha256="f8fd0aeb66252dfcc638f14d9be1e2362fdaf2ca86bde0444ff4d5cc961b560f")
    version("0.19.1", sha256="735146b51bbd3dcb6b0f87819c64bf3115f7fb9fa2e3a7fe9966e3346a8abc79")
    version("0.18.0", sha256="91b0f7954709ced5d6ad44d0e2b872675300d834573a569bb516eb46916e3102")
    version("0.17.0", sha256="025729d6a26ffd53cb54b4d86196f62c01d1813a4360c627546c6eb60ce3dd4b")

    depends_on("c", type="build")  # generated

    depends_on("icu4c")

    depends_on("gettext", type="build")
    depends_on("pkgconfig", type="build")
    depends_on("python@2.7:", type="build")

    depends_on("valgrind~mpi~boost", type="test")

    def url_for_version(self, version):
        if version >= Version("0.21.1"):
            return super().url_for_version(version)
        url_fmt = (
            "https://github.com/rockdaboot/libpsl/releases/download/libpsl-{0}/libpsl-{0}.tar.gz"
        )
        return url_fmt.format(version)

    def configure_args(self):
        spec = self.spec

        args = [f"PYTHON={spec['python'].command.path}"]

        if self.run_tests:
            args.append("--enable-valgrind-tests")
        else:
            args.append("--disable-valgrind-tests")

        return args
