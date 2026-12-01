# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class Tpm2Tss(AutotoolsPackage):
    """OSS implementation of the TCG TPM2 Software Stack (TSS2)"""

    homepage = "https://tpm2-software.github.io/"
    url = "https://github.com/tpm2-software/tpm2-tss/archive/3.0.0.tar.gz"

    maintainers("robertexternbrink")

    license("BSD-2-Clause")

    version(
        "4.2.3",
        sha256="8c383fca3ccc1c37c4103ecc7b10e8bfad5663bd4968237d02e9fd8367c8dae5",
        url="https://github.com/tpm2-software/tpm2-tss/releases/download/4.2.3/tpm2-tss-4.2.3.tar.gz",
    )
    version(
        "4.1.7",
        sha256="d54293e9dab7f6457783c229ed63737912cfed22443aa52534af3498a70f45c3",
        url="https://github.com/tpm2-software/tpm2-tss/releases/download/4.1.7/tpm2-tss-4.1.7.tar.gz",
    )
    with default_args(deprecated=True):
        version("4.1.1", sha256="da5b09d5a82d381f7bbd2e1d2db494213f7148659cfaf1b9e423b4df62f48504")
        version("3.0.0", sha256="e88e91aeee2e01ccc45596fb8afcc3b521a660dcebe5a6e1b14ea5e9e5c15cf5")
        version("2.4.2", sha256="1cec5e834a6a750b138cabcd100b3fcd12b16cd21fa4f9103739914743511f75")
        version("2.4.1", sha256="cc6f0691307f3c65d5a1375e2cd22508cc72850dbc70eb820b892f0b3d0cbea2")

    depends_on("c", type="build")  # generated

    with when("@:4.1.1"):
        depends_on("autoconf", type="build")
        depends_on("automake", type="build")
        depends_on("libtool", type="build")
        depends_on("m4", type="build")
        depends_on("autoconf-archive", type="build")

    with when("@4.1.7:"):
        depends_on("pkgconfig", type="build")
        depends_on("json-c@0.13:")
        depends_on("openssl@1.1:")
        depends_on("uuid")

    depends_on("json-c")
    depends_on("curl")
    depends_on("doxygen", type="build", when="@:2.4.2")
    depends_on("libgcrypt", when="@:2.4.2")

    @when("@:2.4.2")
    def setup_build_environment(self, env: EnvironmentModifications) -> None:
        env.prepend_path("ACLOCAL_PATH", self.spec["libgcrypt"].prefix.share.aclocal)
        env.prepend_path("ACLOCAL_PATH", self.spec["autoconf-archive"].prefix.share.aclocal)

    @when("@3.0.0:4.1.1")
    def setup_build_environment(self, env: EnvironmentModifications) -> None:
        env.prepend_path("ACLOCAL_PATH", self.spec["autoconf-archive"].prefix.share.aclocal)

    @when("@:4.1.1")
    def autoreconf(self, spec, prefix):
        sh = which("sh", required=True)
        sh("./bootstrap")
