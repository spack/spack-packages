# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Hyperscan(CMakePackage):
    """High-performance regular expression matching library."""

    homepage = "https://www.hyperscan.io/"
    url = "https://github.com/intel/hyperscan/archive/v5.2.1.tar.gz"

    license("BSD-2-Clause")

    version("5.4.2.1", sha256="7119ef2db45c98abd816ba789aae82fdfd1a0b240bb40a88bac2d90933a346df")
    # CVE-2022-29486, CVE-2023-28711 and others
    version(
        "v5.2.1",
        sha256="fd879e4ee5ecdd125e3a79ef040886978ae8f1203832d5a3f050c48f17eec867",
        url="https://github.com/intel/hyperscan/archive/v5.2.1.tar.gz",
        deprecated=True,
    )
    # Fork with support for aarch64, which has no release with security fixes
    version(
        "5.2.1.aarch64",
        sha256="d2ac1669154ec27b794b64d026ad09caecee6e5e17fd35107595a7517711d2b9",
        url="https://github.com/kunpengcompute/hyperscan/archive/v5.2.1.aarch64.tar.gz",
    )

    requires("platform=linux")
    requires("target=x86_64:", when="@5.4.2.1:")
    requires("target=x86_64:", when="@v5.2.1")
    requires("target=aarch64:", when="@5.2.1.aarch64")

    depends_on("c", type="build")  # generated
    depends_on("cxx", type="build")  # generated

    depends_on("boost+exception+serialization+random+graph+container")
    depends_on("openssl", when="@5.4.2.1:")
    depends_on("pcre")
    depends_on("python", type="build")
    depends_on("ragel", type="build")
    depends_on("util-linux", type="build", when="@5.4.2.1:")

    @when("@5.4.2.1:")
    def patch(self):
        # the compiler does not find libcrypto.so, as it is not in a default directory
        libcrypto = find_libraries("libcrypto", self.spec["openssl"].prefix, recursive=True)[0]
        filter_file(
            'LIBCRYPTO_SO=$("$@" --print-file-name=libcrypto.so)',
            f"LIBCRYPTO_SO={libcrypto}",
            "cmake/build_wrapper.sh",
            string=True,
        )

    def flag_handler(self, name, flags):
        # MAP_ANONYMOUS is not declared with -std=c99
        if name == "cflags" and self.spec.satisfies("@5.4.2.1"):
            flags.append("-D_DEFAULT_SOURCE")
        return (flags, None, None)
