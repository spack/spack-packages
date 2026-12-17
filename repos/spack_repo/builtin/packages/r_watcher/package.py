# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.r import RPackage

from spack.package import *


class RWatcher(RPackage):
    """Watch the file system for changes using libfswatch."""

    cran = "watcher"

    license("MIT AND Apache-2.0")

    version("0.2.3", sha256="1ffeadeed89bd64022762e8c585133b7efa6c9395e52b02c7acbbfca53b83e74")

    depends_on("c", type="build")
    depends_on("cxx", type="build")

    with default_args(type=("build", "run")):
        depends_on("r@3.5:")
        depends_on("r-later")
        depends_on("r-r6")
        depends_on("r-rlang")

    def configure_vars(self):
        return ["WATCHER_LIBS=1"]
