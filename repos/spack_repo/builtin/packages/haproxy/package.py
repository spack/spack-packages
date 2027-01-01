# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.makefile import MakefilePackage

from spack.package import *


class Haproxy(MakefilePackage):
    """
    HAProxy is a single-threaded, event-driven, non-blocking engine
    combining a very fast I/O layer with a priority-based scheduler.
    """

    homepage = "https://www.haproxy.org"
    url = "https://www.haproxy.org/download/2.1/src/haproxy-2.1.0.tar.gz"

    version("3.5.1", sha256="a3913d802e364dfe6be7d4ccea4b52960167b5a7060933a262b904b39242ec9f")

    # The 2.1 series reached end of life in 2021.
    with default_args(deprecated=True):
        version(
            "2.1.12", sha256="acebbf932f2703ee287d6e945bd845cde8c9db9a13f7cbb2a99671499c558056"
        )
        version("2.1.1", sha256="57e75c1a380fc6f6aa7033f71384370899443c7f4e8a4ba289b5d4350bc76d1a")
        version("2.1.0", sha256="f268efb360a0e925137b4b8ed431f2f8f3b68327efb2c418b266e535d8e335a0")

    depends_on("c", type="build")  # generated

    depends_on("libxcrypt", when="platform=linux")

    def url_for_version(self, version):
        url = "https://www.haproxy.org/download/{0}/src/haproxy-{1}.tar.gz"
        return url.format(version.up_to(2), version)

    @property
    def common_args(self):
        if self.spec.satisfies("platform=linux"):
            target = "linux-glibc"
        elif self.spec.satisfies("platform=darwin"):
            target = "osx"
        else:
            target = "generic"
        return [f"TARGET={target}", f"CC={spack_cc}", f"PREFIX={self.prefix}"]

    def build(self, spec, prefix):
        make(*self.common_args)

    def install(self, spec, prefix):
        make("install", *self.common_args)
