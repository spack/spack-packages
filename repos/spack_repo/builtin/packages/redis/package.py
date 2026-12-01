# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.makefile import MakefilePackage

from spack.package import *


class Redis(MakefilePackage):
    """Redis is an in-memory data structure store,
    used as a database, cache and message broker.
    It supports data structures such as strings, hashes, lists, sets, sorted
    sets with range queries, bitmaps, hyperloglogs, geospatial indexes with
    radius queries and streams. Redis has built-in replication, Lua scripting,
    LRU eviction, transactions and different levels of on-disk persistence,
    and provides high availability via Redis Sentinel and automatic
    partitioning with Redis Cluster
    """

    homepage = "https://redis.io"
    urls = [
        "https://download.redis.io/releases/redis-7.4.0.tar.gz",
        "https://github.com/redis/redis/archive/refs/tags/7.4.0.tar.gz",
    ]
    git = "https://github.com/redis/redis.git"

    maintainers("lpottier")

    license("BSD-3-Clause", when="@:7.2")
    license("LicenseRef-Redis-Source-Available-2.0 OR SSPL-1.0", when="@7.4:7")
    license("LicenseRef-Redis-Source-Available-2.0 OR SSPL-1.0 OR AGPL-3.0-only", when="@8:")

    version(
        "8.12.0",
        sha256="07e2477372566acf587e32c1abc8af088ad901fb2c725388ec9a5bef29c47319",
        url="https://github.com/redis/redis/archive/refs/tags/8.12.0.tar.gz",
    )
    version("7.4.0", sha256="57b47c2c6682636d697dbf5d66d8d495b4e653afc9cd32b7adf9da3e433b8aaf")

    depends_on("c", type="build")  # generated
    depends_on("cxx", type="build")  # generated

    variant("tls", default=False, when="@6:", description="Builds with TLS support")
    depends_on("openssl@1.1:", type=("build", "link"), when="+tls")

    variant(
        "systemd",
        default=False,
        description="Builds with systemd support (systemd development libraries required)",
    )

    depends_on("pkgconfig", type="build", when="@8.12: +systemd")
    depends_on("systemd", type=("build", "link"), when="@8.12: +systemd")

    @property
    def build_targets(self):
        use_tls = "yes" if "+tls" in self.spec else "no"
        use_systemd = "yes" if "+systemd" in self.spec else "no"
        flags = ["BUILD_TLS={0}".format(use_tls), "USE_SYSTEMD={0}".format(use_systemd)]
        if self.spec.satisfies("@8.12:"):
            return ["-C", "src"] + flags
        return flags

    @property
    def install_targets(self):
        targets = ["PREFIX={0}".format(self.spec.prefix), "install"]
        if self.spec.satisfies("@8.12:"):
            return self.build_targets + targets
        return targets

    @run_after("install")
    def install_conf(self):
        mkdirp(self.prefix.conf)
        install("redis.conf", self.prefix.conf)
