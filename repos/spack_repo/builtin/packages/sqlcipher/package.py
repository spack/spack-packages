# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)
from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class Sqlcipher(AutotoolsPackage):
    """SQLCipher is an SQLite extension that provides 256 bit AES encryption
    of database files.
    """

    homepage = "https://www.zetetic.net/sqlcipher/"
    url = "https://github.com/sqlcipher/sqlcipher/archive/v4.4.1.tar.gz"
    git = "https://github.com/sqlcipher/sqlcipher.git"

    maintainers("rmsds")

    license("BSD-3-Clause")

    version("4.20.0", sha256="38705f51b61ac0636a5fd064f9a77fafabc7227b2aa2513f1b14c8bb1102affc")
    version(
        "4.6.1",
        sha256="d8f9afcbc2f4b55e316ca4ada4425daf3d0b4aab25f45e11a802ae422b9f53a3",
        deprecated=True,
    )

    depends_on("c", type="build")  # generated
    depends_on("cxx", type="build")  # generated

    depends_on("openssl")
    depends_on("tcl", type="build", when="@:4.6")
    extends("tcl@8.6:", when="@4.7:")
    depends_on("zlib-api")

    def setup_build_environment(self, env):
        if self.spec.satisfies("@4.7:"):
            env.set("TCLLIBDIR", self.prefix.lib.sqlite3)

    def configure_args(self):
        if self.spec.satisfies("@4.7:"):
            return [
                "--with-tempstore=yes",
                "CFLAGS=-DSQLITE_HAS_CODEC -DSQLITE_EXTRA_INIT=sqlcipher_extra_init "
                "-DSQLITE_EXTRA_SHUTDOWN=sqlcipher_extra_shutdown",
                "LDFLAGS=-lcrypto",
            ]
        return ["--enable-tempstore=yes", "CFLAGS=-DSQLITE_HAS_CODEC"]
