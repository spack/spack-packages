# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage
from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack_repo.builtin.build_systems.sourceforge import SourceforgePackage

from spack.package import *


class Tclap(CMakePackage, AutotoolsPackage, SourceforgePackage):
    """Templatized C++ Command Line Parser"""

    homepage = "https://tclap.sourceforge.net"

    maintainers("robertexternbrink")

    sourceforge_mirror_path = "tclap/tclap-1.2.2.tar.gz"

    license("MIT")

    build_system(
        conditional("autotools", when="@:1.2"), conditional("cmake", when="@1.6:"), default="cmake"
    )

    version(
        "1.6.0",
        sha256="2ed4bb7655cb4feb7a0432311f1194875bf2d61d6624bf3e513fa101cb0bcb10",
        url="https://downloads.sourceforge.net/project/tclap/v1.6.0/tclap-1.6.0.tar.gz",
    )
    version("1.2.5", sha256="bb649f76dae35e8d0dcba4b52acfd4e062d787e6a81b43f7a4b01275153165a6")
    version("1.2.4", sha256="634c5b59dbb1ccbc9d6a5f6de494a257e29a3f59dcb6fc30445ff39b45188574")
    version("1.2.3", sha256="19e7db5281540f154348770bc3a7484575f4f549aef8e00aabcc94b395f773c9")
    version("1.2.2", sha256="f5013be7fcaafc69ba0ce2d1710f693f61e9c336b6292ae4f57554f59fde5837")
    version("1.2.1", sha256="9f9f0fe3719e8a89d79b6ca30cf2d16620fba3db5b9610f9b51dd2cd033deebb")

    depends_on("cxx", type="build")  # generated
    depends_on("cmake@3.13:", type="build", when="build_system=cmake")

    conflicts(
        "%gcc@:12", when="@1.6:", msg="TCLAP uses std::format, which requires GCC 13 or later"
    )

    def cmake_args(self):
        return [
            self.define("BUILD_DOC", False),
            self.define("BUILD_EXAMPLES", False),
            self.define("BUILD_TESTING", False),
        ]
