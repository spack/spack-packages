# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage
from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Clamav(CMakePackage, AutotoolsPackage):
    """Open source antivirus engine for detecting trojans,
    viruses, malware & other malicious threats."""

    homepage = "https://www.clamav.net/"
    url = "https://www.clamav.net/downloads/production/clamav-0.101.2.tar.gz"

    maintainers("robertexternbrink")

    license("GPL-2.0-only")

    build_system(conditional("cmake", when="@0.105:"), "autotools", default="cmake")

    version(
        "1.5.5",
        sha256="90284644e5568732c15fc4f4312fd0f09ac14c14e5b29fba3909d4da4e281b1e",
        url="https://github.com/Cisco-Talos/clamav/releases/download/clamav-1.5.5/clamav-1.5.5.tar.gz",
    )
    version(
        "0.101.2",
        sha256="0a12ebdf6ff7a74c0bde2bdc2b55cae33449e6dd953ec90824a9e01291277634",
        deprecated=True,
    )

    depends_on("c", type="build")  # generated
    depends_on("cxx", type="build")  # generated

    depends_on("pkgconfig", type="build")
    depends_on("json-c")
    depends_on("openssl")
    depends_on("pcre", when="build_system=autotools")
    depends_on("yara", when="build_system=autotools")
    depends_on("zlib-api")
    depends_on("bzip2")
    depends_on("curl", type="link")

    with when("build_system=cmake"):
        depends_on("cmake@3.17:", type="build")
        depends_on("rust@1.56:", type="build")
        depends_on("json-c@0.15:")
        depends_on("libxml2")
        depends_on("pcre2")
        depends_on("iconv")
        depends_on("ncurses")

    depends_on("rust@1.87:", type="build", when="@1.5.5:")

    def setup_build_environment(self, env):
        if self.spec.satisfies("build_system=cmake"):
            env.set("CARGO_HOME", join_path(self.stage.path, "cargo-home"))
            env.set("CARGO_NET_OFFLINE", "true")
            env.set("OPENSSL_DIR", self.spec["openssl"].prefix)

    def cmake_args(self):
        return [
            self.define("BYTECODE_RUNTIME", "interpreter"),
            self.define("ENABLE_MILTER", False),
            self.define("ENABLE_SYSTEMD", False),
            self.define("ENABLE_TESTS", False),
        ]

    def configure_args(self):
        spec = self.spec
        args = [
            "--enable-llvm=no",
            "--with-libjson=%s" % spec["json-c"].prefix,
            "--with-openssl=%s" % spec["openssl"].prefix,
            "--with-pcre=%s" % spec["pcre"].prefix,
            "--with-zlib=%s" % spec["zlib-api"].prefix,
            "--with-bzip2=%s" % spec["bzip2"].prefix,
        ]
        return args
