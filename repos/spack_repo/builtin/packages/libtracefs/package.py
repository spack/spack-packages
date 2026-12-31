# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.meson import MesonPackage

from spack.package import *


class Libtracefs(MesonPackage):
    """Library for interacting with the Linux kernel tracing filesystem."""

    homepage = "https://git.kernel.org/pub/scm/libs/libtrace/libtracefs.git/about/"
    url = "https://git.kernel.org/pub/scm/libs/libtrace/libtracefs.git/snapshot/libtracefs-1.8.4.tar.gz"

    license("LGPL-2.1-only")

    version("1.8.4", sha256="75187bad93e622c94c4a691173e45f08948d38b9a28e9b855b54a3e956d289a6")

    requires("platform=linux")

    depends_on("c", type="build")
    depends_on("meson@0.50:", type="build")
    depends_on("bison", type="build")
    depends_on("flex", type="build")
    depends_on("libtraceevent@1.8.1:")

    def meson_args(self):
        return ["-Ddoc=false", "-Dutest=false"]
