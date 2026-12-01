# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyTesttools(PythonPackage):
    """Extensions to the Python standard library unit testing framework."""

    homepage = "https://github.com/testing-cabal/testtools"
    pypi = "testtools/testtools-2.3.0.tar.gz"

    maintainers("robertexternbrink")

    license("MIT")

    version("2.9.2", sha256="64f35fc503ac0e51310e0be9f4336533d26e375f343fda39da72c62d4b9ddb6e")
    version("2.3.0", sha256="5827ec6cf8233e0f29f51025addd713ca010061204fdea77484a2934690a0559")

    depends_on("python@3.10:", when="@2.8:", type=("build", "run"))
    depends_on("py-hatchling", when="@2.7.1:", type="build")
    depends_on("py-hatch-vcs", when="@2.7.1:", type="build")
    depends_on("py-setuptools", when="@:2.7", type="build")
