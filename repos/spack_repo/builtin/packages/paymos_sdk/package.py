# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class PaymosSdk(CMakePackage):
    """Header-only C++17 SDK for the Paymos custodial crypto payments API
    (https://api.paymos.io), HMAC-SHA256 request signing, and
    X-Webhook-Signature verification."""

    homepage = "https://paymos.io/docs/server-sdks"
    url = "https://github.com/Paymos-labs/cpp-sdk/archive/refs/tags/v1.0.3.tar.gz"
    git = "https://github.com/Paymos-labs/cpp-sdk.git"

    maintainers("paymos-dev")

    license("MIT", checked_by="paymos-dev")

    version("1.0.3", sha256="36059585322a3822dc48ae2860f345d8ab76aff2218143283782bf1b29ce6e1f")

    depends_on("cxx", type="build")
    depends_on("cmake@3.15:", type="build")

    conflicts("%gcc@:7", msg="paymos-sdk requires a C++17-capable compiler")
    conflicts("%clang@:5", msg="paymos-sdk requires a C++17-capable compiler")
    conflicts("%apple-clang@:10", msg="paymos-sdk requires a C++17-capable compiler")

    def patch(self):
        filter_file(
            "project(paymos-sdk VERSION 1.0.2 LANGUAGES CXX)",
            "project(paymos-sdk VERSION {0} LANGUAGES CXX)".format(self.version),
            "CMakeLists.txt",
            string=True,
        )
        filter_file(
            "COMPATIBILITY SameMajorVersion",
            "COMPATIBILITY SameMajorVersion\n    ARCH_INDEPENDENT",
            "CMakeLists.txt",
            string=True,
        )

    def cmake_args(self):
        return [self.define("PAYMOS_BUILD_TESTS", self.run_tests)]
