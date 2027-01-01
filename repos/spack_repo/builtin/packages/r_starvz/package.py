# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.r import RPackage

from spack.package import *


class RStarvz(RPackage):
    """Performance analysis workflow that combines the power of the R
    language (and the tidyverse realm) and many auxiliary tools to provide
    a consistent, flexible, extensible, fast, and versatile framework for
    the performance analysis of task-based applications that run on top of
    the StarPU runtime (with its MPI (Message Passing Interface) layer for
    multi-node support). Its goal is to provide a fruitful prototypical
    environment to conduct performance analysis hypothesis-checking for
    task-based applications that run on heterogeneous (multi-GPU,
    multi-core) multi-node HPC (High-performance computing) platforms."""

    cran = "starvz"

    maintainers("viniciusvgp")

    license("GPL-3.0-only")

    version("0.8.4", sha256="7752a89a408a63af43f1130f724a69ee0b2c81f7ccedbbf0f1adb5283148fabb")

    variant(
        "starpu",
        default=False,
        description="Add StarPU (with FxT) for converting traces with starpu_fxt_tool",
    )

    variant("pajeng", default=False, description="Add PajeNG tools used by phase 1")

    depends_on("cxx", type="build")

    depends_on("r@3.6.0:", type=("build", "run"))
    depends_on("r-magrittr", type=("build", "run"))
    depends_on("r-dplyr", type=("build", "run"))
    depends_on("r-ggplot2", type=("build", "run"))
    depends_on("r-tibble", type=("build", "run"))
    depends_on("r-rlang", type=("build", "run"))
    depends_on("r-tidyr", type=("build", "run"))
    depends_on("r-patchwork", type=("build", "run"))
    depends_on("r-purrr", type=("build", "run"))
    depends_on("r-readr@1.4.0:", type=("build", "run"))
    depends_on("r-stringr", type=("build", "run"))
    depends_on("r-yaml", type=("build", "run"))
    depends_on("r-lpsolve", type=("build", "run"))
    depends_on("r-gtools", type=("build", "run"))
    depends_on("r-data-tree", type=("build", "run"))
    depends_on("r-rcolorbrewer", type=("build", "run"))
    depends_on("r-zoo", type=("build", "run"))
    depends_on("r-rcpp@1.0.6:", type=("build", "run"))
    depends_on("r-arrow", type=("build", "run"))
    depends_on("r-bh", type=("build", "run"))

    # Optional external tools used by the phase 1 scripts (inst/tools)
    depends_on("starpu+fxt", type="run", when="+starpu")
    depends_on("pajeng", type="run", when="+pajeng")

    def setup_run_environment(self, env: EnvironmentModifications):
        # Make the starvz scripts (inst/tools) available, same as
        r_lib_dir = self.spec["r"].package.r_lib_dir
        env.prepend_path("PATH", join_path(self.prefix, r_lib_dir, "starvz", "tools"))
