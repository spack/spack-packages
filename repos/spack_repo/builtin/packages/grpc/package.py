# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)
from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Grpc(CMakePackage):
    """A high performance, open-source universal RPC framework."""

    homepage = "https://grpc.io"
    url = "https://github.com/grpc/grpc/archive/v1.59.1.tar.gz"

    license("Apache-2.0 AND BSD-3-Clause AND MIT")

    version("1.86.1", sha256="b53ea98ecd8f5faeb0243aa51e9890ebe2e3350c7c1fbb32b5704cea08d95f29")
    version("1.85.5", sha256="e1dca506f1a97fc78f5b7d9d8325fe8fc5255e9224b6911892df4e747a9424e4")
    version("1.84.4", sha256="2c4f0364004aa8da40a9c2c7b23967c7e9fe67248d4fef77b7e202fa56be08d5")
    version("1.83.2", sha256="c0abd89d9870cb61e3ba83fdd4acf7ab2726156a3975c94689a654a3e0ce9918")
    version("1.82.3", sha256="bdb04cdb004911ad9cbb40fd979c1f8d5eaea4ab545819cfb5e1edeee6fa024c")
    version("1.81.2", sha256="9d583a7b05705b2b911efc6011e65dcc3246277ece2a953e4432b6df093be294")
    version("1.80.1", sha256="96041a694ba3ec445059a95bf2b9c805b6763c255e669a30e1156e8e2ea24fc9")

    with default_args(deprecated=True):
        # Deprecate non-latest patch releases
        version(
            "1.85.0", sha256="78d933f81e66d88c9f7a5ac419aa929691ef62b61d32a92f69c16aabf21ffabe"
        )
        version(
            "1.84.1", sha256="e3cd1dbeedc989a6bf863bc1f0762a7cd1feff5cfae7d520481a541ad23ca85e"
        )

    variant("shared", default=False, description="Build shared instead of static libraries")
    variant(
        "codegen",
        default=True,
        description="Builds code generation plugins for protobuf compiler (protoc)",
    )
    variant(
        "cxxstd",
        default="11",
        values=("11", "14", "17"),
        multi=False,
        description="Use the specified C++ standard when building.",
    )

    depends_on("c", type="build")
    depends_on("cxx", type="build")

    depends_on("protobuf")
    depends_on("protobuf@3.22:", when="@1.55:")
    # older versions require the removed header file <google/protobuf/compiler/php/php_generator.h>
    depends_on("protobuf@:33", when="@:1.71")
    # https://github.com/grpc/grpc/commit/dfdda9eb9d308640ea6947f3ad16c86d7b89d7fd
    depends_on("protobuf@:29", when="@:1.68")

    depends_on("openssl")
    depends_on("openssl@:3", when="@:1.84")
    depends_on("zlib-api")
    depends_on("c-ares")

    with when("@1.27:"):
        depends_on("abseil-cpp")
        # missing includes: https://github.com/grpc/grpc/commit/bc044174401a0842b36b8682936fc93b5041cf88
        depends_on("abseil-cpp@:20230802", when="@:1.61")
        depends_on("abseil-cpp@20240116.1:20240117.0", when="@1.67")
        depends_on("abseil-cpp@20240722.0", when="@1.78")

    depends_on("re2+pic", when="@1.33.1:")

    # Later versions require a copy of the grpc-proto library
    for grpc_proto_args in [
        {"when": "@1.85:", "commit": "dd549fc4ed04b60b0fdd3866b82ef0a7c87c6e4f"},
        {"when": "@1.84", "commit": "ec30f589e2519d595688b9a42f88a91bdd6b733f"}
    ]:
        resource(
            name="grpc-proto",
            git="https://github.com/grpc/grpc-proto.git",
            destination="third_party/grpc-proto/",
            placement={"grpc": "grpc"},
            **grpc_proto_args
        )

    def cmake_args(self):
        args = [
            self.define_from_variant("BUILD_SHARED_LIBS", "shared"),
            self.define_from_variant("gRPC_BUILD_CODEGEN", "codegen"),
            self.define_from_variant("CMAKE_CXX_STANDARD", "cxxstd"),
            "-DgRPC_BUILD_CSHARP_EXT:Bool=OFF",
            "-DgRPC_INSTALL:Bool=ON",
            # Tell grpc to skip vendoring and look for deps via find_package:
            "-DgRPC_CARES_PROVIDER:String=package",
            "-DgRPC_ZLIB_PROVIDER:String=package",
            "-DgRPC_SSL_PROVIDER:String=package",
            "-DgRPC_PROTOBUF_PROVIDER:String=package",
            "-DgRPC_USE_PROTO_LITE:Bool=OFF",
            # TODO: Add systemd dependency
            "-DgRPC_USE_SYSTEMD:Bool=OFF",
            "-DgRPC_PROTOBUF_PACKAGE_TYPE:String=CONFIG",
            # Disable tests:
            "-DgRPC_BUILD_TESTS:BOOL=OFF",
            "-DgRPC_GFLAGS_PROVIDER:String=none",
            "-DgRPC_BENCHMARK_PROVIDER:String=none",
        ]
        if self.spec.satisfies("@1.27.0:"):
            args.append("-DgRPC_ABSL_PROVIDER:String=package")
        if self.spec.satisfies("@1.33.1:"):
            args.append("-DgRPC_RE2_PROVIDER:String=package")
        return args

    def patch(self):
        # GCC 13+ and Clang 15+ removed implicit transitive includes (e.g. <string>,
        # <cstdint>, <limits>, <algorithm>). Inject them into the portability header
        # The includes were added added in grpc v1.70.0
        if self.spec.satisfies("@:1.69") and (
            self.spec.satisfies("%gcc@13:") or self.spec.satisfies("%clang@15:")
        ):
            filter_file(
                r"(#define GRPC_SUPPORT_PORT_PLATFORM_H)",
                r"\1"
                "\n// Added by Spack: fix missing transitive includes for GCC 13+ / Clang 15+\n"
                "#if defined(__cplusplus)\n"
                "#include <algorithm>\n"
                "#include <cstdint>\n"
                "#include <limits>\n"
                "#include <string>\n"
                "#endif\n",
                join_path(self.stage.source_path, "include/grpc/support/port_platform.h"),
            )

            # glob.cc uses std::min/std::max but omits <algorithm>
            # File location changed in grpc 1.67.0+
            if self.spec.satisfies("@1.67"):
                glob_path = join_path(self.stage.source_path, "src/core/lib/gprpp/glob.cc")
            else:
                glob_path = join_path(self.stage.source_path, "src/core/util/glob.cc")

            filter_file(
                r'(#include "absl/strings/string_view.h")',
                '#include <algorithm>\n#include "absl/strings/string_view.h"',
                glob_path,
            )
