# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.r import RPackage

from spack.package import *


class RArrow(RPackage):
    """'Apache' 'Arrow' <https://arrow.apache.org/> is a cross-language
    development platform for in-memory data. It specifies a standardized
    language-independent columnar memory format for flat and hierarchical
    data, organized for efficient analytic operations on modern
    hardware. This package provides an interface to the 'Arrow C++'
    library."""

    cran = "arrow"

    maintainers("viniciusvgp")

    license("Apache-2.0")

    version("24.0.0", sha256="632ba889554539d684b2f036ba1fa0f1c8c7994fdbcd5b5135e5717ad0d973e7")

    depends_on("c", type="build")
    depends_on("cxx", type="build")

    depends_on("r@4.1:", type=("build", "run"))
    depends_on("r-assertthat", type=("build", "run"))
    depends_on("r-bit64@0.9-7:", type=("build", "run"))
    depends_on("r-glue", type=("build", "run"))
    depends_on("r-purrr", type=("build", "run"))
    depends_on("r-r6", type=("build", "run"))
    depends_on("r-rlang@1.0.0:", type=("build", "run"))
    depends_on("r-tidyselect@1.0.0:", type=("build", "run"))
    depends_on("r-vctrs", type=("build", "run"))
    depends_on("r-cpp11@0.4.2:", type=("build", "run"))

    depends_on("pkgconfig", type="build")

    arrow_versions = (
        "@24.0.0",
    )

    for v in arrow_versions:
        depends_on("arrow+csv+filesystem+compute+parquet+zlib" + v, when=v)

    def setup_build_environment(self, env):
        arrow_prefix = self.spec["arrow"].prefix
        env.set("ARROW_HOME", arrow_prefix)
        env.set("LIBARROW_BINARY", "FALSE")
        env.set("LIBARROW_BUILD", "FALSE")

