# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class Patchutils(AutotoolsPackage):
    """This is patchutils, a collection of tools that operate on patch
    files."""

    homepage = "http://cyberelk.net/tim/software/patchutils/"
    url = "https://github.com/twaugh/patchutils/releases/download/0.4.5/patchutils-0.4.5.tar.xz"

    maintainers("robertexternbrink")

    license("GPL-2.0-or-later")

    version("0.4.5", sha256="8386a35a4d2d3cbc28fdcc93c5be007c382c78e3ee079070139f0d822e013325")

    # These releases are available as tag archives and need autoreconf.
    version(
        "0.4.2",
        sha256="2ff95f11946558ce63f4d1167abaccbffd49750152346d5304e03ad884304ad6",
        url="https://github.com/twaugh/patchutils/archive/refs/tags/0.4.2.tar.gz",
    )
    version(
        "0.4.0",
        sha256="7c693849a1a18688fbe1bddac38847fb56e467a749aabc7c671c9fe353049323",
        url="https://github.com/twaugh/patchutils/archive/refs/tags/0.4.0.tar.gz",
    )
    version("0.3.4", sha256="cf55d4db83ead41188f5b6be16f60f6b76a87d5db1c42f5459d596e81dabe876")

    depends_on("c", type="build")  # generated
    with when("@=0.4.0,=0.4.2"):
        depends_on("autoconf", type="build")
        depends_on("automake", type="build")
        depends_on("libtool", type="build")
