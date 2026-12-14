# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.makefile import MakefilePackage

from spack.package import *


class Libpathrs(MakefilePackage):
    """A C and Rust library for confined path resolution on Linux."""

    homepage = "https://github.com/cyphar/libpathrs"
    url = "https://github.com/cyphar/libpathrs/releases/download/v0.2.7/libpathrs-0.2.7.tar.xz"

    license("MPL-2.0 OR LGPL-3.0-or-later")

    version("0.2.7", sha256="a9ea171854601347b9472394ee003313a6b765e304843b37e05ddfef9ae1a595")

    resource(
        name="cargo-vendor",
        url="https://github.com/cyphar/libpathrs/releases/download/v0.2.7/libpathrs.vendor.tar.zst",
        sha256="1c353b448c7b24651d6554420521c1649103492d5d5d6d4530f3cbb28fb7e1e6",
        expand=False,
        placement={"libpathrs.vendor.tar.zst": "libpathrs.vendor.tar.zst"},
        when="@0.2.7",
    )

    requires("platform=linux")
    depends_on("llvm+clang+lld", type="build")
    depends_on("rust@1.63:", type="build")
    depends_on("util-linux", type="build")
    depends_on("zstd+programs", type="build")

    sanity_check_is_file = ["include/pathrs.h", "lib/libpathrs.so", "lib/pkgconfig/pathrs.pc"]

    def edit(self, spec, prefix):
        tar = which("tar", required=True)
        tar(
            f"--use-compress-program={spec['zstd'].prefix.bin.zstd}",
            "-xf",
            "libpathrs.vendor.tar.zst",
        )
        mkdirp(".cargo")
        with open(join_path(".cargo", "config.toml"), "w", encoding="utf-8") as config:
            config.write(
                '[source.crates-io]\nreplace-with = "vendored-sources"\n\n'
                '[source.vendored-sources]\ndirectory = "vendor"\n'
            )

    def build(self, spec, prefix):
        # The shared and static library targets temporarily edit the same Cargo.toml.
        make(
            "release",
            f"EXTRA_RUSTC_FLAGS=-C linker={spec['llvm'].prefix.bin.clang}",
            f"EXTRA_CARGO_FLAGS=--locked --offline --jobs {make_jobs}",
            parallel=False,
        )

    def install(self, spec, prefix):
        Executable("./install.sh")(f"--prefix={prefix}", f"--libdir={prefix.lib}")
