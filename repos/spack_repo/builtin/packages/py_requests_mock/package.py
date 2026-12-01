# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyRequestsMock(PythonPackage):
    """Mock out responses from the requests package."""

    homepage = "https://requests-mock.readthedocs.io/"
    pypi = "requests-mock/requests-mock-1.7.0.tar.gz"

    maintainers("robertexternbrink")

    version("1.12.1", sha256="e9e12e333b525156e82a3c852f22016b9158220d2f47454de9cae8a77d371401")
    version("1.7.0", sha256="88d3402dd8b3c69a9e4f9d3a73ad11b15920c6efd36bc27bf1f701cf4a8e4646")

    depends_on("python@3.5:", when="@1.12.1:", type=("build", "run"))
    depends_on("py-setuptools", type="build")
    depends_on("py-setuptools@56:", when="@1.12:", type="build")
    depends_on("py-setuptools-scm", when="@1.12:", type="build")
    depends_on("py-requests@2.22:2", when="@1.12:", type=("build", "run"))
