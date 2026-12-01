# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.ruby import RubyPackage

from spack.package import *


class RubyMustache(RubyPackage):
    """Inspired by ctemplate and et, Mustache is a framework-agnostic way to
    render logic-free views."""

    homepage = "https://github.com/mustache/mustache"
    url = "https://github.com/mustache/mustache/archive/v1.1.1.tar.gz"

    license("MIT")

    version(
        "1.1.3",
        sha256="75bdfeaa17e4af168fae2c262867b2992087aef39d8580965cb90d37a7d093c2",
        url="https://rubygems.org/downloads/mustache-1.1.3.gem",
        expand=False,
    )
    # CVE-2026-130001
    version(
        "1.1.1",
        sha256="9ab4a9842a37d5278789ba26152b0b78f649e3020266809ec33610a89f7e65ea",
        deprecated=True,
    )

    depends_on("ruby@2.0:", type=("build", "run"))
