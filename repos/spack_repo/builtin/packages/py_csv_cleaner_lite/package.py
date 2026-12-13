# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyCsvCleanerLite(PythonPackage):
    """Free lite CSV cleaner: trim whitespace, drop empty rows/columns
    and remove exact duplicate rows."""

    homepage = "https://bailey3039.github.io/csv-cleaner-toolkit/"
    pypi = "csv-cleaner-lite/csv_cleaner_lite-0.1.2.tar.gz"

    maintainers("bailey3039")

    license("MIT")

    version(
        "0.1.2",
        sha256="9bd984735d082b14b584a22cb4742d455689a72213ea6d4c4f345d25ad1d3644",
    )

    depends_on("python@3.8:", type=("build", "run"))
    depends_on("py-setuptools@61:", type="build")
