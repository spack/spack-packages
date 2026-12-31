# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Deepmdkit(CMakePackage):
    """DeePMD-kit is a package written in Python/C++, designed to minimize the effort
    required to build deep learning-based model of interatomic potential energy
    and force field and to perform molecular dynamics (MD). This brings new hopes
    to addressing the accuracy-versus-efficiency dilemma in molecular simulations.
    Applications of DeePMD-kit span from finite molecules to extended systems and
    from metallic systems to chemically bonded systems."""

    homepage = "https://github.com/deepmodeling/deepmd-kit"
    url = "https://github.com/deepmodeling/deepmd-kit/archive/v3.0.2.tar.gz"
    git = "https://github.com/deepmodeling/deepmd-kit.git"

    license("LGPL-3.0", checked_by="mkrack")

    maintainers("mkrack")

    version("3.2.1", sha256="feb64c0f1253ee5255edf9290337d6c00377beddac5567af879a4d789beb0237")
    version("3.2.0", sha256="37a86e487c9d4fd3dff497cbbb3cdecc346b01a3381dc65545ffe5182aa5e030")
    version("3.1.3", sha256="4387128aab98d9819b3484957a8857030f805cbab90c035c509ea87a72b182fa")
    version("3.1.2", sha256="8042a4939c5c0eba4f1c8adc530a83343630c42f9e268dff372c03ae0ec3f1f2")
    version("3.1.0", sha256="45f13df9ed011438d139a7f61416b8d7940f63c47fcde53180bfccd60c9d22ee")
    version("3.0.2", sha256="b828d3a44730ea852505abbdb24ea5b556f2bf8b16de5a9c76018ed1ced7121b")

    variant("tensorflow", default=False, description="Enable TensorFlow interface")
    variant("pytorch", default=False, description="Enable PyTorch interface")
    variant("jax", default=False, description="Enable JAX interface")
    variant("build_testing", default=False, description="Build test and enable coverage")
    variant("native_optimization", default=False, description="Enable native optimization")
    variant("dp_using_c_api", default=True, description="Build third-party interface with C API")

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("cmake@3.25.2:", type="build", when="@3.1.1:")

    depends_on("py-torch", when="+pytorch")

    requires("+jax", when="+tensorflow")

    root_cmakelists_dir = "source"

    build_targets = ["deepmd_c"]

    def cmake_args(self):
        args = [
            self.define_from_variant("ENABLE_TENSORFLOW", "tensorflow"),
            self.define_from_variant("ENABLE_PYTORCH", "pytorch"),
            self.define_from_variant("ENABLE_JAX", "jax"),
            self.define_from_variant("BUILD_TESTING", "build_testing"),
            self.define_from_variant("ENABLE_NATIVE_OPTIMIZATION", "native_optimization"),
            self.define_from_variant("DP_USING_C_API", "dp_using_c_api"),
        ]
        # The PyTorch headers require C++20 starting with version 2.14,
        # which DeePMD-kit sets itself starting with version 3.2.1
        if self.spec.satisfies("@:3.2.0 +pytorch ^py-torch@2.14:"):
            args.append(self.define("CMAKE_CXX_STANDARD", "20"))
        if self.spec.satisfies("+pytorch platform=darwin"):
            # Avoid that CMake picks up a PyTorch installed by Homebrew,
            # if an external package like GCC adds its prefix to the search path
            torch_lib = self.spec["py-torch"].libs.directories[0]
            args += [
                self.define("TORCH_LIBRARY", join_path(torch_lib, "libtorch.dylib")),
                self.define("c10_LIBRARY", join_path(torch_lib, "libc10.dylib")),
            ]
            # DeePMD-kit always assumes the old C++ ABI on macOS, but GCC uses the new one
            if self.spec.satisfies("%cxx=gcc"):
                args.append(self.define("OP_CXX_ABI", "1"))
        return args
