# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *

class PyAstroplan(PythonPackage):
    """Observation planning package for astronomers."""

    homepage = "https://github.com/astropy/astroplan"
    pypi = "astroplan/astroplan-1.0.tar.gz"

    license("BSD-3-Clause")

    version("1.0", sha256="1f71c532c6875ad2e89e9b46d97232887574f8c75f6b6719a2e03282d0dfca71")
    version("0.10.1", sha256="39d97c3377e1630abff3a94d8c956980f77a3e809e27a0376dd7d30abe3b6959")

    depends_on("py-setuptools", type="build")
    depends_on("py-setuptools@77.0.1:", type="build", when="@1.0:")
    depends_on("py-setuptools-scm", type="build")

    depends_on("python@3.12:", type=("build", "run"), when="@1.0:")
    depends_on("py-numpy@1.26:", type=("build", "run"), when="@1.0:")
    depends_on("py-astropy@6.1:", type=("build", "run"), when="@1.0:")
    depends_on("py-tzdata@2023.3:", type=("build", "run"), when="@1.0:")

    depends_on("py-numpy", type=("build", "run"), when="@0.10.1")
    depends_on("py-astropy@4:", type=("build", "run"), when="@0.10.1")
    depends_on("py-pytz", type=("build", "run"), when="@0.10.1")
    depends_on("py-six", type=("build", "run"), when="@0.10.1")
