# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.r import RPackage

from spack.package import *


class RRsolnp(RPackage):
    """General Non-Linear Optimization.

    General Non-linear Optimization Using Augmented Lagrange Multiplier
    Method."""

    cran = "Rsolnp"

    version("2.0.1", sha256="3b221100abdd1dd5b8d2df9325cc4e28b2ad2a6bd5069594c83f04f331c36792")
    version("1.16", sha256="3142776062beb8e2b45cdbc4fe6e5446b6d33505253d79f2890fe4178d9cf670")

    depends_on("cxx", type="build", when="@2.0.0:")

    depends_on("r@2.10.0:", type=("build", "run"))
    depends_on("r@3.0.2:", type=("build", "run"), when="@2.0.0:")
    depends_on("r-future-apply", type=("build", "run"), when="@2.0.0:")
    depends_on("r-numderiv", type=("build", "run"), when="@2.0.0:")
    depends_on("r-rcpp@0.10.6:", type=("build", "run"), when="@2.0.0:")
    depends_on("r-rcpparmadillo", type=("build", "run"), when="@2.0.0:")
    depends_on("r-truncnorm", type=("build", "run"))
