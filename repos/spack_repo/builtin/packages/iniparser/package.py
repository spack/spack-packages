# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems import cmake, makefile

from spack.package import *


class Iniparser(cmake.CMakePackage, makefile.MakefilePackage):
    """This modules offers parsing of ini files from the C level."""

    homepage = "http://ndevilla.free.fr/iniparser/"
    url = "https://github.com/ndevilla/iniparser/archive/v4.1.tar.gz"

    maintainers("robertexternbrink")

    license("MIT")

    build_system(
        conditional("cmake", when="@4.3.2:"),
        conditional("makefile", when="@:4.2"),
        default="cmake",
    )

    version("4.3.2", sha256="e9eb6be555c30fbef87e5a07333fcff6ef8c5bbbdc5710321bbad7ebae0612a7")
    version("4.2", sha256="dbcbaf3aedb4f88a9fc0df4b315737ddd10e6c37918e3d89f0ecc475333bde4d")
    version("4.1", sha256="960daa800dd31d70ba1bacf3ea2d22e8ddfc2906534bf328319495966443f3ae")
    version("4.0", sha256="e0bbd664bb3f0d64c21ac2d67a843b1c7a3a9710e96393344d170ab8b33e92ba")
    version("3.2", sha256="4a60b8e29d33d24b458749404e1ff2bcbfedd53ad800757daeed7955599fdce4")
    version("3.1", sha256="73b88632dc16c2839f5d9ac7e6ec7a41415a68e590f75d0580b302af4a5d821d")

    depends_on("c", type="build")  # generated
    depends_on("cmake@3.18:", type="build", when="build_system=cmake")


class CMakeBuilder(cmake.CMakeBuilder):
    def cmake_args(self):
        return [self.define("BUILD_TESTING", False)]

    @run_after("install")
    def install_compatibility_headers(self):
        for header in ("dictionary.h", "iniparser.h"):
            symlink(join_path("iniparser", header), join_path(self.prefix.include, header))


class MakefileBuilder(makefile.MakefileBuilder):
    def install(self, pkg, spec, prefix):
        mkdirp(prefix.include)
        mkdirp(prefix.lib)
        install("src/*.h", prefix.include)
        install("libiniparser.*", prefix.lib)
