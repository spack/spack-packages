# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.go import GoPackage

from spack.package import *


class Gocryptfs(GoPackage):
    """Encrypted overlay filesystem written in Go"""

    homepage = "https://nuetzlich.net/gocryptfs/"

    maintainers("snehring")

    license("MIT", checked_by="snehring")

    version("2.7.0", sha256="52a271a12bcab3b2e51c0e7baa53a2beeebc9f811d8b28d6b23662a2b70e5680")
    version("2.6.1", sha256="ebb45acdaa3e980f466a189fc1bce909822e3091383878d07b4eaa524689c250")
    version("2.5.1", sha256="b2e69d382caef598ffa1071b8d5f6e9df30d38fe2f9e9b0bee0d2e7436654f6d")
    version("2.4.0", sha256="26a93456588506f4078f192b70e7816b6a4042a14b748b28a50d2b6c9b10e2ec")

    depends_on("c", type="build")  # generated

    depends_on("go@1.16:", type="build")
    depends_on("go@1.19:", type="build", when="@2.5:")
    depends_on("go@1.26.0:", type="build", when="@2.7:")

    depends_on("openssl")
    depends_on("pkgconfig", type="build")

    def url_for_version(self, version):
        # Upstream ships both archives. Keep the existing checksums through 2.6.1
        # and use vendored Go modules for offline builds starting with 2.7.
        archive = "src-deps" if version >= Version("2.7") else "src"
        return f"https://github.com/rfjakob/gocryptfs/releases/download/v{version}/gocryptfs_v{version}_{archive}.tar.gz"

    @property
    def all_urls(self):
        # Let Spack discover releases using both archive names.
        return [self.url_for_version(v) for v in self.versions]

    @property
    def ldflags(self):
        if self.spec.satisfies("@2.7:"):
            return [f"-X main.GitVersion=v{self.version}"]
        return []
