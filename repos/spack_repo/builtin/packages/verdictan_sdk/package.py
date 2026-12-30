# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.generic import Package

from spack.package import *


class VerdictanSdk(Package):
    """C and C++ clients for the Verdictan gateway and control-plane API.

    Use libcurl to send model requests and list agents, gateways and policies.
    """

    homepage = "https://verdictan.com/docs/api/"
    url = "https://github.com/verdictan/sdk/archive/refs/tags/v0.1.2.tar.gz"

    license("MIT")

    version("0.1.2", sha256="7b6c13cdb3eef32252329865902023121aec2ec4e5d4f742ddd254caa2e28db3")

    depends_on("c", type="build")
    depends_on("curl")

    def install(self, spec, prefix):
        cc = Executable(spack_cc)
        cc("-std=c11", "-fPIC", "-c", "c/verdictan.c", "c/bindings.c")
        which("ar")("rcs", "libverdictan.a", "verdictan.o", "bindings.o")
        mkdirp(prefix.lib, prefix.include)
        install("libverdictan.a", prefix.lib)
        filter_file("../c/verdictan.h", "verdictan.h", "cpp/verdictan.hpp", string=True)
        install("c/verdictan.h", prefix.include)
        install("cpp/verdictan.hpp", prefix.include)
