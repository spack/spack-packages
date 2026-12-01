# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class Haveged(AutotoolsPackage):
    """A Linux entropy source using the HAVEGE algorithm."""

    homepage = "https://github.com/jirka-h/haveged"
    url = "https://github.com/jirka-h/haveged/archive/v1.9.13/haveged-1.9.13.tar.gz"

    maintainers("robertexternbrink")

    license("GPL-3.0-or-later")

    version("1.9.27", sha256="098ec77c32bbb185f81eeabec93d67139c50573fe671286cba8a3d9dc865f310")
    version(
        "1.9.13",
        sha256="d17bd22fa1745daca5ac72e014ed3b0fe5720da4c115953124b1bf2a0aa2b04b",
        deprecated=True,
    )

    depends_on("c", type="build")  # generated
