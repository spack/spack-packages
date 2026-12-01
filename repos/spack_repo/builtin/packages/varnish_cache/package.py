# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

import os
import shlex

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class VarnishCache(AutotoolsPackage):
    """This is Varnish Cache, the high-performance HTTP accelerator."""

    homepage = "https://www.varnish.org/"
    url = "https://github.com/varnishcache/varnish-cache/archive/refs/tags/varnish-6.4.0.tar.gz"

    maintainers("robertexternbrink")

    license("BSD-2-Clause")

    version(
        "9.1.0",
        sha256="fe615fa024c801d12928e7eea0e822ba93ab625a585841143c36ae02d5bcc37a",
        url="https://github.com/varnish/varnish/releases/download/varnish-9.1.0/varnish-9.1.0.tar.gz",
    )
    version(
        "7.6.1",
        sha256="6cfa30d761fa5edf33322048564cda3ee99de93ee57732c10f720d98d12f1899",
        deprecated=True,
    )

    patch("docs-tcp-keepalive.patch", when="@=9.1.0")

    depends_on("c", type="build")  # generated
    depends_on("c", type="run", when="@=9.1.0")

    depends_on("autoconf", type="build")
    depends_on("automake", type="build")
    depends_on("libtool", type="build")
    depends_on("m4", type="build")
    depends_on("pkgconfig", type="build")
    depends_on("openssl", when="@9.1.0:")
    depends_on("ncurses", when="@9.1.0:")
    depends_on("pcre2")
    depends_on("readline")
    depends_on("python", type=("build", "run"))
    depends_on("py-sphinx", type=("build", "run"))
    depends_on("py-docutils", type=("build", "run"))

    @run_after("configure", when="@=9.1.0")
    def use_vcl_runtime_compiler(self):
        # Varnish compiles VCL after installation. Keep configure's flags and
        # replace just the build wrapper with the selected C compiler.
        compiler = shlex.quote(self.spec["c"].package.cc.replace("%", "%%"))
        compiler = compiler.replace("\\", "\\\\").replace('"', r"\"")
        command = '#define VCC_CC "exec '
        filter_file(
            f"{command}{os.environ['CC']} ",
            lambda _: f"{command}{compiler} ",
            join_path(self.stage.source_path, "config.h"),
            string=True,
        )
