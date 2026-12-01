# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class Kbd(AutotoolsPackage):
    """The kbd project contains tools for managing Linux console
    (Linux console, virtual terminals, keyboard, etc.) - mainly,
    what they do is loading console fonts and keyboard maps."""

    homepage = "https://kbd-project.org/"
    url = "https://github.com/legionus/kbd/archive/v2.3.0.tar.gz"

    maintainers("robertexternbrink")

    license("GPL-2.0-or-later")

    version(
        "2.10.0",
        sha256="6e5ca4f8d76ee9e3a8db700b667f13e12aac9933828a64e1aaad93d26be9b479",
        url="https://cdn.kernel.org/pub/linux/utils/kbd/kbd-2.10.0.tar.xz",
    )
    version("2.3.0", sha256="28f05450cfde08259341b9641d222027844c075f77a2bac6ce143b3f33a6eb4e")
    version("2.2.90", sha256="a310a915f474c85ee28cd860677a34a529aca940daa44634a428dd6df58c196e")
    version("2.2.0", sha256="5dec023c7a05b4d11d8ae795f59fab2b0bacfcc5c20a3d534dc7566cfe47ccf7")

    depends_on("c", type="build")  # generated

    depends_on("autoconf", type="build")
    depends_on("automake", type="build")
    depends_on("libtool", type="build")
    depends_on("m4", type="build")
    depends_on("libpam")

    with when("@2.10:"):
        depends_on("diffutils", type="build")
        depends_on("gettext", type=("build", "link"))
        depends_on("gzip", type="build")
        depends_on("pkgconfig", type="build")
        depends_on("bzip2")
        depends_on("libxkbcommon@1.6:")
        depends_on("xz")
        depends_on("zlib-api")
        depends_on("zstd")

    # glibc added strlcpy and strlcat in 2.38.
    depends_on("libbsd", when="@2.10: ^glibc@:2.37")
    patch("libbsd-strl.patch", when="@2.10: ^glibc@:2.37")
    patch("tall-font-test-uapi.patch", when="@=2.10.0")
    patch("vlock-libintl.patch", when="@=2.10.0")

    def setup_build_environment(self, env):
        if self.spec.satisfies("@2.10: ^glibc@:2.37"):
            env.append_flags("LIBS", self.spec["libbsd"].libs.ld_flags)
        if self.spec.satisfies("@=2.10.0 ^glibc@:2.33"):
            # The decompression backends use dlopen, which moved into libc in glibc 2.34.
            env.append_flags("LIBS", "-ldl")
