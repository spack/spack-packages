# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.r import RPackage

from spack.package import *


class RCigarillo(RPackage):
    """Parse and manipulate CIGAR strings from sequence alignments."""

    bioc = "cigarillo"

    license("Artistic-2.0")

    with default_args(get_full_repo=True):
        version("1.4.0", commit="df87f583ddd5b7eeb8893127be4afbe63627f6fd")  # bioc 3.24

    depends_on("c", type="build")
    depends_on("r-biocgenerics", type=("build", "run"))
    depends_on("r-biostrings", type=("build", "run"))
    depends_on("r-iranges", type=("build", "run"))
    depends_on("r-s4vectors@0.47.2:", type=("build", "run"))
