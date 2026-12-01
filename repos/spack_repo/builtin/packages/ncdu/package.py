# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.generic import Package

from spack.package import *


class Ncdu(Package):
    """Ncdu is a disk usage analyzer with an ncurses interface. It is designed
    to find space hogs on a remote server where you don't have an entire
    gaphical setup available, but it is a useful tool even on regular desktop
    systems. Ncdu aims to be fast, simple and easy to use, and should be able
    to run in any minimal POSIX-like environment with ncurses installed.
    """

    homepage = "https://dev.yorhel.nl/ncdu"
    url = "https://dev.yorhel.nl/download/ncdu-1.11.tar.gz"

    maintainers("robertexternbrink")

    license("MIT")

    version(
        "2.13.0",
        sha256="425cd86b1100ebd85c852f9f8a37aaa29a2bd81685ed0c7ff1ca6a7e95a95d7e",
        url="https://github.com/BratishkaErik/ncdu/releases/download/v2.13.0/ncdu-2.13.0-src.tar.gz",
    )
    version(
        "1.24.1",
        sha256="23f7f5b2139a5529ffa01c078f623f4077379b334328129c91530ec5089ac420",
        url="https://github.com/BratishkaErik/ncdu/releases/download/v1.24.1/ncdu-1.24.1-src.tar.gz",
    )
    version("1.22", sha256="0ad6c096dc04d5120581104760c01b8f4e97d4191d6c9ef79654fa3c691a176b")
    version("1.19", sha256="30363019180cde0752c7fb006c12e154920412f4e1b5dc3090654698496bb17d")
    version("1.18.1", sha256="7c0fa1eb29d85aaed4ba174164bdbb8f011b5c390d017c57d668fc7231332405")
    version("1.17", sha256="810745a8ed1ab3788c87d3aea4cc1a14edf6ee226f764bcc383e024ba56adbf1")
    version("1.16", sha256="2b915752a183fae014b5e5b1f0a135b4b408de7488c716e325217c2513980fd4")
    version("1.15.1", sha256="b02ddc4dbf1db139cc6fbbe2f54a282770380f0ca5c17089855eab52a9ea3fb0")
    version("1.14.2", sha256="947a7f5c1d0cd4e338e72b4f5bc5e2873651442cec3cb012e04ad2c37152c6b1")
    version("1.13", sha256="f4d9285c38292c2de05e444d0ba271cbfe1a705eee37c2b23ea7c448ab37255a")
    version("1.12", sha256="820e4e4747a2a2ec7a2e9f06d2f5a353516362c22496a10a9834f871b877499a")
    version("1.11", sha256="d0aea772e47463c281007f279a9041252155a2b2349b18adb9055075e141bb7b")
    version("1.10", sha256="f5994a4848dbbca480d39729b021f057700f14ef72c0d739bbd82d862f2f0c67")
    version("1.9", sha256="ea7349544a9da77764293d84e52862110ab49ee29b949158bc4bab908d3dd3a5")
    version("1.8", sha256="42aaf0418c05e725b39b220166a9c604a9c54c0fbf7692c9c119b36d0ed5d099")
    version("1.7", sha256="70dfe10b4c0843050ee17ab27b7ad4d65714682f117079b85d779f83431fb333")

    with when("@2.13.0"):
        # Zig's system package directory is keyed by the hashes in the manifests.
        resource(
            name="translate-c",
            url="https://codeberg.org/ziglang/translate-c/archive/2.0.2.tar.gz",
            sha256="0055bf8e96089eccb2bd231798d26526b8c99bb0f8c387282f711507b64813c8",
            destination="zig-packages",
            placement="translate_c-2.0.2-Q_BUWvBNBwBgPKQJPblip6M7AHNK_IPNPmyv4rSIQMQc",
        )
        resource(
            name="aro",
            url="https://codeberg.org/ziglang/arocc/archive/630d99ed60fe61ccabe721f1af60881f8b2adde3.tar.gz",
            sha256="0405d59ed5894cb549bc26ea484fa27c48df34d703b25a3cb878a50c299b2609",
            destination="zig-packages",
            placement="aro-0.0.0-JSD1QvCRNwC2O1Jkop9TO6sXb1U1vhrH8FnYK1VdEMKn",
        )

    depends_on("c", type="build")  # generated
    depends_on("gmake", type="build")
    depends_on("ncurses")
    depends_on("pkgconfig", type="build")

    depends_on("zig@0.17", type="build", when="@2:")
    depends_on("zstd", when="@2:")

    def setup_build_environment(self, env):
        if self.spec.satisfies("@2:"):
            env.set("ZIG_GLOBAL_CACHE_DIR", join_path(self.stage.path, "zig-global-cache"))

    def install(self, spec, prefix):
        if spec.satisfies("@2:"):
            make(
                "install",
                f"PREFIX={prefix}",
                f"ZIG={spec['zig'].prefix.bin.zig}",
                "ZIG_FLAGS=--release=fast --system zig-packages -fsys=ncurses -fsys=zstd",
            )
            return

        configure("--prefix=%s" % prefix, "--with-ncurses=%s" % spec["ncurses"])

        make()
        make("install")
