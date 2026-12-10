# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.r import RPackage

from spack.package import *


class RDataTree(RPackage):
    """Create tree structures from hierarchical data, and traverse the
    tree in various orders. Aggregate, cumulate, print, plot, convert to
    and from data.frame and more. Useful for decision trees, machine
    learning, finance, conversion from and to JSON, and many other
    applications."""

    cran = "data.tree"

    maintainers("viniciusvgp")

    license("GPL-2.0-or-later")

    version("1.2.0", sha256="febb39f5878ad0d64b243d08d596116389ba1bc7a35807b2e851fda48e554f22")

    depends_on("r@3.5:", type=("build", "run"))
    depends_on("r-r6", type=("build", "run"))
    depends_on("r-stringi", type=("build", "run"))

