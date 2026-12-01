# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPeriodictable(PythonPackage):
    """nose extends the test loading and running features of unittest,
    making it easier to write, find and run tests."""

    pypi = "periodictable/periodictable-1.4.1.tar.gz"

    maintainers("robertexternbrink")

    version(
        "2.1.0",
        sha256="e32d1bb533eead8d2d3cc3d94400fa5bd5036aef452451866374fbac1b134b98",
        url="https://github.com/python-periodictable/periodictable/archive/83b643f4ca4c7d8cf5202c13e32921b572da9896.tar.gz",
    )
    version("1.5.0", sha256="b020c04c6765d21903e4604a76ca33cda98677003fe6eb48ed3690cfb03253b2")
    version("1.4.1", sha256="f42e66f6efca33caec4f27dad8d6a6d4e59da147ecf5adfce152cb84e7bd160b")

    depends_on("python@3.8:", when="@2.0.1:", type=("build", "run"))
    depends_on("python@3.10:", when="@2.1:", type=("build", "run"))
    depends_on("py-setuptools", type="build")
    depends_on("py-numpy", type=("build", "run"))
    depends_on("py-pyparsing", type=("build", "run"))
    depends_on("py-pyparsing@3:", when="@2.1:", type=("build", "run"))
