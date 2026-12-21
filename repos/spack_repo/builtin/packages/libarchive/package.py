# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

import sys

from spack_repo.builtin.build_systems import autotools, cmake
from spack_repo.builtin.build_systems.autotools import AutotoolsPackage
from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *

IS_WINDOWS = sys.platform == "win32"


class Libarchive(AutotoolsPackage, CMakePackage):
    """libarchive: C library and command-line tools for reading and
    writing tar, cpio, zip, ISO, and other archive formats."""

    homepage = "https://www.libarchive.org"
    url = "https://www.libarchive.org/downloads/libarchive-3.1.2.tar.gz"

    maintainers("haampie")

    license("BSD-2-Clause AND BSD-3-Clause AND Public-Domain")

    version("3.8.10", sha256="a1bffbe5152cfe869751179e7b16648c87c461cb8c46eee75062efbe164cc57c")
    version("3.8.5", sha256="8a60f3a7bfd59c54ce82ae805a93dba65defd04148c3333b7eaa2102f03b7ffd")
    version("3.8.0", sha256="191b5b24811499d5c2e5efa3248975fa6daa5e6a227700cc7b8e54d6d7c06eef")
    version("3.7.9", sha256="aa90732c5a6bdda52fda2ad468ac98d75be981c15dde263d7b5cf6af66fd009f")
    version("3.7.8", sha256="a123d87b1bd8adb19e8c187da17ae2d957c7f9596e741b929e6b9ceefea5ad0f")
    version("3.7.7", sha256="4cc540a3e9a1eebdefa1045d2e4184831100667e6d7d5b315bb1cbc951f8ddff")
    version("3.7.6", sha256="b4071807367b15b72777c2eaac80f42c8ea2d20212ab279514a19fe1f6f96ef4")
    version("3.7.5", sha256="37556113fe44d77a7988f1ef88bf86ab68f53d11e85066ffd3c70157cc5110f1")

    build_system("cmake", "autotools", default="autotools")
    requires("build_system=cmake", when="platform=windows")

    variant(
        "libs",
        default="static,shared",
        values=("static", "shared"),
        multi=True,
        description="What libraries to build",
    )

    # TODO: BLAKE2 is missing
    variant(
        "compression",
        default="bz2lib,lz4,lzo2,lzma,zlib,zstd",
        values=("bz2lib", "lz4", "lzo2", "lzma", "zlib", "zstd"),
        multi=True,
        description="Supported compression",
    )

    # default to win32 libraries on Windows to reduce dag size where possible
    # retain default for other platforms
    xar_default = "win32xmllite" if IS_WINDOWS else "libxml2"
    variant(
        "xar",
        default=xar_default,
        values=("libxml2", "expat", conditional("win32xmllite", when="@3.8: platform=windows")),
        description="What library to use for xar support",
    )

    crypto_default = "cng" if IS_WINDOWS else "openssl"
    variant(
        "crypto",
        default=crypto_default,
        values=("mbedtls", "nettle", "openssl", conditional("cng", when="platform=windows")),
        description="What crypto library to use for mtree and xar hashes",
    )

    variant(
        "programs",
        values=any_combination_of("bsdtar", "bsdcpio", "bsdcat"),
        description="What executables to build",
    )
    variant("iconv", default=True, description="Support iconv")

    depends_on("c", type="build")  # generated
    depends_on("cxx", type="build")  # generated

    with when("build_system=autotools"):
        depends_on("pkgconfig", type="build")

    depends_on("bzip2", when="compression=bz2lib")
    depends_on("lz4", when="compression=lz4")
    depends_on("lzo", when="compression=lzo2")
    depends_on("xz", when="compression=lzma")
    depends_on("zlib-api", when="compression=zlib")
    depends_on("zstd", when="compression=zstd")

    depends_on("nettle", when="crypto=nettle")
    depends_on("openssl", when="crypto=openssl")
    depends_on("mbedtls@2.0:2 +pic", when="crypto=mbedtls")

    depends_on("libxml2", when="xar=libxml2")
    depends_on("expat", when="xar=expat")

    depends_on("iconv", when="+iconv")

    # With both, upstream's CMake installs archive.lib as the DLL's import library and
    # the static library as archive_static.lib, a name consumers do not look for.
    conflicts(
        "libs=shared,static",
        when="platform=windows",
        msg="On Windows, build libarchive with either libs=shared or libs=static",
    )

    # NOTE: `make check` is known to fail with the Intel compilers
    # The build test suite cannot be built with Intel


class AutotoolsBuilder(autotools.AutotoolsBuilder):
    def configure_args(self):
        spec = self.spec
        args = ["--without-libb2"]
        args += self.with_or_without("compression")
        args += self.enable_or_disable("programs")

        # So that a shared object can link libarchive.a
        args.append("--with-pic")

        # Otherwise configure links any libacl it finds, including the host's
        args.append("--disable-acl")

        # Handle crypto explicitly: "cng" is Windows/CMake-only and unknown to configure
        for opt in ("mbedtls", "nettle", "openssl"):
            args.append(
                "--with-{0}".format(opt)
                if spec.satisfies(f"crypto={opt}")
                else "--without-{0}".format(opt)
            )

        if spec.satisfies("+iconv"):
            if spec["iconv"].name == "libiconv":
                args.append(f"--with-libiconv-prefix={spec['iconv'].prefix}")
            else:
                args.append("--without-libiconv-prefix")
        else:
            args.append("--without-iconv")

        if spec.satisfies("xar=expat"):
            args.append("--with-expat")
        else:
            args.append("--without-expat")

        if spec.satisfies("xar=libxml2"):
            args.append("--with-xml2")
        else:
            args.append("--without-xml2")

        return args


class CMakeBuilder(cmake.CMakeBuilder):
    @run_before("cmake")
    def drop_static_library(self):
        """Upstream always builds and installs the archive_static target, and only
        BUILD_SHARED_LIBS adds the shared one. For libs=shared, take archive_static
        out of the default build and install; it is still built if the programs or
        tests link it, which cmake_args avoids."""
        if self.spec.satisfies("libs=static"):
            return
        cmakelists = join_path(self.pkg.stage.source_path, "libarchive", "CMakeLists.txt")
        filter_file(
            r"^ADD_LIBRARY\(archive_static STATIC ",
            "ADD_LIBRARY(archive_static STATIC EXCLUDE_FROM_ALL ",
            cmakelists,
        )
        filter_file(
            r"^(\s*)INSTALL\(TARGETS archive_static\s*$",
            r"\1INSTALL(TARGETS archive_static EXCLUDE_FROM_ALL",
            cmakelists,
        )

    def cmake_args(self):
        spec = self.spec
        shared = spec.satisfies("libs=shared")

        args = [
            self.define("ENABLE_LIBB2", False),  # TODO: libb2 not yet in Spack
            self.define("BUILD_SHARED_LIBS", shared),
            # Link the programs against the library being installed
            self.define("ENABLE_TAR_SHARED", shared),
            self.define("ENABLE_CPIO_SHARED", shared),
            self.define("ENABLE_CAT_SHARED", shared),
            self.define("ENABLE_UNZIP_SHARED", shared),
            # The test suite links archive_static
            self.define("ENABLE_TEST", self.pkg.run_tests),
            self.define_from_variant("ENABLE_ICONV", "iconv"),
            # Compression
            self.define("ENABLE_BZip2", spec.satisfies("compression=bz2lib")),
            self.define("ENABLE_LZ4", spec.satisfies("compression=lz4")),
            self.define("ENABLE_LZO", spec.satisfies("compression=lzo2")),
            self.define("ENABLE_LZMA", spec.satisfies("compression=lzma")),
            self.define("ENABLE_ZLIB", spec.satisfies("compression=zlib")),
            self.define("ENABLE_ZSTD", spec.satisfies("compression=zstd")),
            # Crypto
            self.define("ENABLE_OPENSSL", spec.satisfies("crypto=openssl")),
            self.define("ENABLE_NETTLE", spec.satisfies("crypto=nettle")),
            self.define("ENABLE_MBEDTLS", spec.satisfies("crypto=mbedtls")),
            # XAR
            self.define("ENABLE_LIBXML2", spec.satisfies("xar=libxml2")),
            self.define("ENABLE_EXPAT", spec.satisfies("xar=expat")),
            # Programs
            self.define("ENABLE_TAR", spec.satisfies("programs=bsdtar")),
            self.define("ENABLE_CPIO", spec.satisfies("programs=bsdcpio")),
            self.define("ENABLE_CAT", spec.satisfies("programs=bsdcat")),
        ]

        if spec.satisfies("platform=windows"):
            args.append(self.define("ENABLE_CNG", spec.satisfies("crypto=cng")))
            if spec.satisfies("@3.8:"):
                args.append(
                    self.define("ENABLE_WIN32_XMLLITE", spec.satisfies("xar=win32xmllite"))
                )

        return args
