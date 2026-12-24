# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class OpentelemetryCpp(CMakePackage):
    """The C++ implementation of OpenTelemetry: its API, its SDK, and its exporters
    over OTLP."""

    homepage = "https://opentelemetry.io/docs/languages/cpp/"
    url = "https://github.com/open-telemetry/opentelemetry-cpp/archive/refs/tags/v1.30.0.tar.gz"
    git = "https://github.com/open-telemetry/opentelemetry-cpp.git"

    maintainers("rapastranac")

    license("Apache-2.0", checked_by="rapastranac")

    version("1.30.0", sha256="85aae7a42d7b71d17e510ddebc85db622d9078cc6d29cf9fb7373014b063859f")

    variant("shared", default=True, description="Build shared libraries")
    variant("otlp_http", default=True, description="Build the OTLP exporters over HTTP")
    variant("otlp_grpc", default=False, description="Build the OTLP exporters over gRPC")
    variant(
        "cxxstd",
        default="17",
        values=("17", "20", "23"),
        multi=False,
        description="Use the specified C++ standard when building",
    )

    depends_on("cxx", type="build")
    depends_on("cmake@3.16:", type="build")

    depends_on("protobuf@21.6:", when="+otlp_http")
    depends_on("protobuf@21.6:", when="+otlp_grpc")
    depends_on("grpc@1.49.2:", when="+otlp_grpc")

    # A static protobuf or gRPC makes the OTLP libraries static, built without -fPIC,
    # and they can't link into the shared exporters.
    with when("+shared"):
        depends_on("protobuf+shared", when="+otlp_http")
        depends_on("protobuf+shared", when="+otlp_grpc")
        depends_on("grpc+shared", when="+otlp_grpc")

    with when("+otlp_http"):
        depends_on("curl@7.81:")
        depends_on("nlohmann-json@3.10.5:", type="build")

    resource(
        name="opentelemetry-proto",
        url="https://github.com/open-telemetry/opentelemetry-proto/archive/refs/tags/v1.11.0.tar.gz",
        sha256="cefb4cf0dee432bdd0eb25af73ed4c996b16e80baea7f98285c413184c1b92ad",
        placement="opentelemetry-proto",
        when="@1.30.0",
    )

    def cmake_args(self):
        return [
            self.define_from_variant("BUILD_SHARED_LIBS", "shared"),
            self.define_from_variant("CMAKE_CXX_STANDARD", "cxxstd"),
            self.define_from_variant("OTELCPP_WITH_OTLP_HTTP", "otlp_http"),
            self.define_from_variant("OTELCPP_WITH_OTLP_GRPC", "otlp_grpc"),
            self.define(
                "OTELCPP_PROTO_PATH", join_path(self.stage.source_path, "opentelemetry-proto")
            ),
            self.define("OTELCPP_BUILD_TESTING", False),
            self.define("OTELCPP_WITH_BENCHMARK", False),
            self.define("OTELCPP_WITH_EXAMPLES", False),
        ]
