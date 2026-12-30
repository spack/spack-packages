# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.r import RPackage

from spack.package import *


class RBiocbaseutils(RPackage):
    """Shared helper functions for Bioconductor developers.

    Provides utilities for manipulating slots, displaying observations and
    labeling function life cycles."""

    bioc = "BiocBaseUtils"

    license("Artistic-2.0")

    with default_args(get_full_repo=True):
        version("1.16.0", commit="9d6b4715f4d5bf2bffc776e18d31101eacca5c17")  # bioc 3.24

    depends_on("r@4.6.0:", type=("build", "run"))
