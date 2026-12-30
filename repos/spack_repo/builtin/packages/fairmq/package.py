# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage, generator

from spack.package import *


class Fairmq(CMakePackage):
    """C++ Message Queuing Library and Framework (https://doi.org/10.5281/zenodo.1689985)"""

    homepage = "https://github.com/FairRootGroup/FairMQ"
    git = "https://github.com/FairRootGroup/FairMQ.git"
    maintainers("dennisklein", "ChristianTackeGSI")

    license("LGPL-3.0-or-later")

    version("develop", branch="dev", submodules=True, get_full_repo=True)
    with default_args(submodules=True, get_full_repo=True, no_cache=True):
        # get_full_repo=True and no_cache=True are needed, because FairMQ's
        # build system reads its version from the git tags, see also
        # https://github.com/spack/spack/issues/19972
        # https://github.com/spack/spack/issues/14344
        version("1.12.0", tag="v1.12.0", commit="b4b2f6bc30534cb600c14935d39aeeef330e2eb3")
        version("1.11.0", tag="v1.11.0", commit="a34fa64dc1cc2bd5efd11f0946974c9ff6d75c84")
        version("1.10.1", tag="v1.10.1", commit="fa64faf3f755e9b00e0af738826718bf5117c8ea")
        version("1.9.2", tag="v1.9.2", commit="24e7a5b8d01aa30c51820f67c13a2cb7bc1ac7da")
        version("1.9.1", tag="v1.9.1", commit="c11506e95878a39837c5af92dc99b4a1248c13ac")
        version("1.8.1", tag="v1.8.1", commit="961eca52761a31a0200c567b44e2b2d6d6e50df3")
        version("1.7.0", tag="v1.7.0", commit="d1c99f7e150c1177dc1cab1b2adc16475cade24e")
        version("1.6.0", tag="v1.6.0", commit="42d27af20fb5cbbbc0b0fdfef1c981d51a8baf87")
        version("1.5.0", tag="v1.5.0", commit="c8fde17b6a10a467035590fd800bb693f50c4826")

    variant(
        "autobind", default=True, when="@1.7:", description="Override the channel autoBind default"
    )
    variant(
        "build_type",
        default="RelWithDebInfo",
        values=("Debug", "Release", "RelWithDebInfo"),
        multi=False,
        description="CMake build type",
    )
    variant(
        "cxxstd",
        default="default",
        values=("default", "17", "20"),
        multi=False,
        description="Use the specified C++ standard when building.",
    )
    variant("examples", default=False, description="Build and install usage examples.")

    generator("make", "ninja", default="ninja")

    depends_on("cxx", type="build")  # generated

    with default_args(type="build"):
        depends_on("cmake@3.15:")
        depends_on("cmake@3.25:", when="@1.12:")
        depends_on("faircmakemodules")
        depends_on("git")

    depends_on("boost@1.66: +container+program_options+filesystem+date_time+regex")
    depends_on("boost@1.74:", when="@1.12:")
    conflicts("^boost@1.88", when="@:1.11")
    conflicts("^boost@1.89:", when="@:1.10.0")
    depends_on("fairlogger@1.6: +pretty")
    depends_on("fairlogger@2.2:", when="@1.12:")
    depends_on("libzmq@4.1.4:")
    depends_on("libzmq@4.3.4:", when="@1.12:")

    conflicts("%gcc@:10", when="@1.12:", msg="FairMQ 1.12 and later needs GCC 11 or later")

    def cmake_args(self):
        args = [
            self.define("DISABLE_COLOR", True),
            self.define("BUILD_TESTING", self.run_tests),
            self.define_from_variant("BUILD_EXAMPLES", "examples"),
            self.define_from_variant("FAIRMQ_CHANNEL_DEFAULT_AUTOBIND", "autobind"),
        ]
        if self.spec.variants["cxxstd"].value != "default":
            args.append(self.define_from_variant("CMAKE_CXX_STANDARD", "cxxstd"))
        return list(filter(bool, args))  # return non-falsy args
