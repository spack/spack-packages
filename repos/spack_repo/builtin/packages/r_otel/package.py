# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.r import RPackage

from spack.package import *


class ROtel(RPackage):
    """OpenTelemetry API for R libraries."""

    cran = "otel"

    license("MIT")

    version("0.3.0", sha256="3fcfca6f950dadeb9448bcf17ba51d21a0f891130d5196e469085e6cc78c9a31")

    depends_on("r@3.6.0:", type=("build", "run"))
