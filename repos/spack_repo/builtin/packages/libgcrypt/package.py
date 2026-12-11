# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class Libgcrypt(AutotoolsPackage):
    """Cryptographic library based on the code from GnuPG."""

    homepage = "https://gnupg.org/software/libgcrypt/index.html"
    url = "https://gnupg.org/ftp/gcrypt/libgcrypt/libgcrypt-1.8.5.tar.bz2"

    maintainers("alalazo")

    license("LGPL-2.1-or-later AND GPL-2.0-or-later")

    version("1.12.5", sha256="e44f3071bd66b6b06b7982af42bef28001984f7ea240f9fa74b575202686cbdd")
    version("1.12.4", sha256="d77f68f48879510e79a2f65977ccc68981781ea0923e5bdffac2a193ea3d660e")
    version("1.12.3", sha256="98d1b0b3202d2b03fa754a35aa3cbbfcf526a3260d8d2ee213748001b1043006")
    version("1.12.2", sha256="7ce33c2492221a0436f96a8500215e9f3e3dcb5fd26a757cd415e7a843babd5e")
    version("1.11.3", sha256="2c6d562e894b2b06eefbc427d12d51ee9d3e50e90012ad6596b4cb3e421a95f2")
    version("1.10.4", sha256="d6d2f835a79711ceba54b53d1081d388d24fb0341d79a268a6557e12908a90a0")

    # https://nvd.nist.gov/vuln/detail/CVE-2026-41989
    with default_args(deprecated=True):
        version(
            "1.12.0", sha256="0311454e678189bad62a7e9402a9dd793025efff6e7449898616e2fc75e0f4f5"
        )
        version(
            "1.11.2", sha256="6ba59dd192270e8c1d22ddb41a07d95dcdbc1f0fb02d03c4b54b235814330aac"
        )
        version(
            "1.11.1", sha256="24e91c9123a46c54e8371f3a3a2502f1198f2893fbfbf59af95bc1c21499b00e"
        )
        version(
            "1.10.3", sha256="8b0870897ac5ac67ded568dcfadf45969cfa8a6beb0fd60af2a9eadc2a3272aa"
        )

    depends_on("c", type="build")

    depends_on("libgpg-error@1.27:")
    depends_on("libgpg-error@1.49:", when="@1.11:")
    depends_on("libgpg-error@1.56:", when="@1.12:")

    def flag_handler(self, name, flags):
        # https://dev.gnupg.org/T7634
        if name == "ldflags" and self.spec.satisfies("@1.11.1 platform=linux"):
            flags.append("-lpthread")

        # We should not inject optimization flags through the wrapper, because
        # the jitter entropy code should never be compiled with optimization
        # flags, and the build system ensures that
        return (None, flags, None)

    # Fixed upstream in 1.10.4
    patch("o_flag_munging-1.10.patch", when="@1.10.0:1.10.3")

    def configure_args(self):
        args = []
        # Since 1.12.3 the aarch64 assembly does not build with Apple's assembler. MacPorts uses
        # --disable-asm too:
        # https://github.com/macports/macports-ports/blob/8949faaf0324208a6e920fa721a9576082c00fe1/devel/libgcrypt/Portfile
        if self.spec.satisfies("@1.12.3: platform=darwin target=aarch64:"):
            args.append("--disable-asm")
        return args

    def check(self):
        # Without this hack, `make check` fails on macOS when SIP is enabled
        # https://bugs.gnupg.org/gnupg/issue2056
        # https://github.com/Homebrew/homebrew-core/pull/3004
        if self.spec.satisfies("platform=darwin"):
            old = self.prefix.lib.join("libgcrypt.20.dylib")
            new = join_path(self.stage.source_path, "src", ".libs", "libgcrypt.20.dylib")
            filename = "tests/.libs/random"

            install_name_tool = Executable("install_name_tool")
            install_name_tool("-change", old, new, filename)

        make("check")
