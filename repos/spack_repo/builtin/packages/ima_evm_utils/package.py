# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class ImaEvmUtils(AutotoolsPackage):
    """IMA/EVM control utilities."""

    homepage = "https://linux-ima.sourceforge.net"
    url = (
        "https://sourceforge.net/projects/linux-ima/files/ima-evm-utils/ima-evm-utils-1.3.2.tar.gz"
    )

    maintainers("robertexternbrink")

    license("LGPL-2.1-or-later")

    version(
        "1.7",
        sha256="b43b9fe6d5eb7faf6c44f1fdd3ac25248de5733af5d00e7b517a2c8370f9d055",
        url="https://github.com/linux-integrity/ima-evm-utils/releases/download/v1.7/ima-evm-utils-1.7.tar.gz",
    )
    version("1.3.2", sha256="c2b206e7f9fbe62a938b7ae59e31906fefae4d5351fe01db739bd8346b75d4a7")
    version("1.3.1", sha256="5304271f31a3601a2af5984942d9bd6c7532597c5a97250c9a4524074fc39925")
    version("1.3", sha256="62e90e8dc6b131a4f34a356114cdcb5bef844f110abbdd5d8b53c449aecc609f")
    version("1.2.1", sha256="ad8471b58c4df29abd51c80d74b1501cfe3289b60d32d1b318618a8fd26c0c0a")

    depends_on("c", type="build")  # generated

    depends_on("autoconf", type="build")
    depends_on("automake", type="build")
    depends_on("libtool", type="build")
    depends_on("m4", type="build")

    with when("@1.7:"):
        depends_on("pkgconfig", type="build")
        depends_on("openssl@0.9.8:")
        depends_on("keyutils")
        depends_on("tpm2-tss")
        depends_on("asciidoc", type="build")
        depends_on("docbook-xsl", type="build")
        depends_on("libxml2", type="build")
        depends_on("libxslt", type="build")

    def configure_args(self):
        if self.spec.satisfies("@1.7:"):
            catalog = self.spec["docbook-xsl"].prefix.join("xsl-catalog")
            return [f"--with-xml-catalog={catalog}"]
        return []
