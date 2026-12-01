# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyFlaky(PythonPackage):
    """Flaky is a plugin for nose or pytest that automatically reruns flaky tests."""

    homepage = "https://github.com/box/flaky"
    pypi = "flaky/flaky-3.7.0.tar.gz"

    maintainers("robertexternbrink")

    version("3.8.1", sha256="47204a81ec905f3d5acfbd61daeabcada8f9d4031616d9bcb0618461729699f5")
    version("3.7.0", sha256="3ad100780721a1911f57a165809b7ea265a7863305acb66708220820caf8aa0d")

    depends_on("python@3.5:", when="@3.8:", type=("build", "run"))

    depends_on("py-setuptools", type=("build"))
