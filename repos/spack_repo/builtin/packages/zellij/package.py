# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cargo import CargoPackage

from spack.package import *


class Zellij(CargoPackage):
    """A terminal workspace with batteries included"""

    homepage = "https://zellij.dev"
    url = "https://github.com/zellij-org/zellij/archive/refs/tags/v0.46.1.tar.gz"
    git = "https://github.com/zellij-org/zellij.git"

    maintainers("spagootie")

    license("MIT", checked_by="spagootie")

    version("0.46.1", sha256="f512621f3f54970ba46fc736e0f6581a438db9da1e5c3a8b69b314296f938a80")
    version("0.46.0", sha256="2dfa237fea447f3cc98954e81b0097b9d25841010036720e11f67880fe7861f0")
    version("0.45.1", sha256="5cbe711437d2a61afd9287165f6aca0bcccb9ab1473633665a5b11ed55467852")
    version("0.45.0", sha256="fba81ade9d3fd93869338553dce394a889e6f28e0e91f98896eb77533bab599b")
    version("0.44.3", sha256="33ae61fc802b59462fed49b424893596d3aa819646bdce53d5602f714c1264fe")
    version("0.44.2", sha256="8a4c1558135e4dc7375fce8db3524c60289fa5eb5877068fcdeed9650140964d")
    version("0.44.1", sha256="a7fb97e7d32c7be977cdc977d4f03a3b6bdb054251b3f2c36bf143671e4a7f08")
    version("0.44.0", sha256="be413dc49d7bff1be6502a1998664b015b77ad55636d72e0497cfc66d4a4cdf6")
    version("0.43.1", sha256="e9fd24190869be6e9e8d731df2ccd0b3b1dd368ae9dbb9d620ec905b83e325ec")
    version("0.43.0", sha256="fd1cb54df0453f7f1340bb293a2682bbeacbd307156aab919acdf715e36b6ee1")

    depends_on("rust@1.95:", type="build")
    depends_on("pkgconfig", type="build")
    depends_on("protobuf", type="build")
    depends_on("curl")
    depends_on("zlib-api")
    depends_on("perl", type="build")
    depends_on("c", type="build")
    depends_on("gmake@4.4:", type="build")
    depends_on("openssl")

    def setup_build_environment(self, env):
        # Use Spack's OpenSSL
        env.set("OPENSSL_NO_VENDOR", "1")
        env.set("OPENSSL_DIR", self.spec["openssl"].prefix)
        # Use Spack's wrapper
        for libdir in self.spec["openssl"].libs.directories:
            env.append_flags("RUSTFLAGS", f"-C link-arg=-Wl,-rpath,{libdir}")
