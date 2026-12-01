# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

import shlex

from spack_repo.builtin.build_systems.ruby import RubyPackage

from spack.package import *


class RubyRdiscount(RubyPackage):
    """Fast Implementation of Gruber's Markdown in C."""

    homepage = "https://dafoster.net/projects/rdiscount/"
    url = "https://github.com/davidfstr/rdiscount/archive/2.2.0.2.tar.gz"

    license("BSD-3-Clause")

    version("2.2.7.5", sha256="614e553b3e7d447985ac8431d16d6078247b22b05d08bbb3ec656e0f5b25aee7")
    # CVE-2026-35201
    version(
        "2.2.0.2",
        sha256="a6956059fc61365c242373b03c5012582d7342842eae38fe59ebc1bc169744db",
        deprecated=True,
    )

    depends_on("c", type="build")  # generated
    depends_on("gmake", type="build")

    depends_on("ruby@1.9.3:", type=("build", "run"))
    depends_on("zlib-api", type="link", when="platform=linux ^ruby@4:")

    def setup_build_environment(self, env):
        if self.spec.satisfies("platform=linux ^ruby@4:"):
            # Ruby's mkmf links its conftests with -lz and uses the compiler from rbconfig.
            zlib_libs = ":".join(self.spec["zlib-api"].libs.directories)
            env.append_flags("CONFIGURE_ARGS", shlex.quote(f"--with-opt-lib={zlib_libs}"))
