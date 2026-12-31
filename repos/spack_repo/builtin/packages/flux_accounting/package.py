# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

import os

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class FluxAccounting(AutotoolsPackage):
    """Bank/accounting interface for the Flux resource manager"""

    homepage = "https://github.com/flux-framework/flux-accounting"
    url = "https://github.com/flux-framework/flux-accounting/releases/download/v0.1.0/flux-accounting-0.1.0.tar.gz"
    git = "https://github.com/flux-framework/flux-accounting.git"
    get_full_repo = True

    maintainers("sam-maloney")

    license("LGPL-3.0-only")

    version("master", branch="master")
    version("0.64.0", sha256="8b15fa88930ec2468c310ce9607a1b09ad7520efc91619a879dafebe0e8fb200")
    version("0.63.0", sha256="2b57b4617ea6c1d4a2bf9f4f841c9d776eb0c2ca759398a4b7e7d6b56484cf3e")
    version("0.62.0", sha256="b6aefc830123d7b69d96b93fef475e77020764bd762dab9d5ca7ac3754f39532")
    version("0.61.0", sha256="e542871141ed7f63c513bbec6ee7e1f3521cb82f8cb796cf022c5d60f41a3c36")

    variant("docs", default=False, description="Build flux-accounting manpages and docs")

    depends_on("jansson@2.10:")
    depends_on("sqlite")

    depends_on("python@3.6:", type=("build", "run"))

    depends_on("flux-core@0.81:", type=("build", "link", "run"))

    with default_args(type="build"):
        depends_on("c")
        depends_on("cxx")
        depends_on("pkgconfig")

        # Need autotools when building on master or from a git ref:
        depends_on("autoconf")
        depends_on("automake")
        depends_on("libtool")

        with when("+docs"):
            depends_on("py-docutils@0.11.0:")
            depends_on("py-sphinx@1.6.7:")
            depends_on("py-sphinx-rtd-theme")

    with default_args(type="test"):
        depends_on("flux-core+security")
        depends_on("jq")
        depends_on("lua")
        depends_on("valgrind")
        depends_on("which")

    def autoreconf(self, spec, prefix):
        if not os.path.exists(self.configure_abs_path):
            with working_dir(self.configure_directory):
                Executable("./autogen.sh")()

    def configure_args(self):
        return self.enable_or_disable("docs")
