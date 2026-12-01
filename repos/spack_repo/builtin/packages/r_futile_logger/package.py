# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.r import RPackage

from spack.package import *


class RFutileLogger(RPackage):
    """A Logging Utility for R.

    Provides a simple yet powerful logging utility. Based loosely on log4j,
    futile.logger takes advantage of R idioms to make logging a convenient and
    easy to use replacement for cat and print statements."""

    cran = "futile.logger"

    maintainers("robertexternbrink")

    version("1.4.9", sha256="496bedbe2e52d06db22a4d659b8e7dd9ad0f1d1f95ead459ec02d05d0ac2b3d6")
    version("1.4.3", sha256="5e8b32d65f77a86d17d90fd8690fc085aa0612df8018e4d6d6c1a60fa65776e4")

    depends_on("r@3.0.0:", type=("build", "run"))
    depends_on("r-lambda-r@1.1.0:", type=("build", "run"))
    depends_on("r-futile-options", type=("build", "run"))
