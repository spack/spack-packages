# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyFixtures(PythonPackage):
    """Fixtures, reusable state for writing clean tests and more."""

    homepage = "https://launchpad.net/python-fixtures"
    pypi = "fixtures/fixtures-3.0.0.tar.gz"

    maintainers("robertexternbrink")

    license("Apache-2.0")

    version("4.3.2", sha256="b7db64014732513f23d12b0c49ae527ba0c0c1f2667ec97d9136d67157ebce5d")
    version("3.0.0", sha256="fcf0d60234f1544da717a9738325812de1f42c2fa085e2d9252d8fff5712b2ef")

    depends_on("python@3.10:", when="@4.2.7:", type=("build", "run"))
    depends_on("py-hatchling", when="@4.2.3:", type="build")
    depends_on("py-hatch-vcs", when="@4.2.3:", type="build")
    depends_on("py-setuptools", when="@:4.2.2", type="build")
