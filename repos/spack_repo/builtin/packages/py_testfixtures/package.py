# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyTestfixtures(PythonPackage):
    """Testfixtures is a collection of helpers and mock objects that are useful
    when writing automated tests in Python."""

    homepage = "https://github.com/Simplistix/testfixtures"
    url = "https://github.com/Simplistix/testfixtures/archive/6.16.0.zip"

    maintainers("robertexternbrink")

    license("MIT")

    version("12.5.0", sha256="3d9eaeb8ec1cb40c67a6474b327c9c12446947eb79e5fe6200350e36abde2804")
    version("6.16.0", sha256="6b5bbca4f7d5692ca4566c60c0383b121d9f1cfecbc3de8442c499a63c264eb8")

    depends_on("python@3.11:", when="@9:", type=("build", "run"))
    depends_on("py-hatchling", when="@11:", type="build")
    depends_on("py-typing-extensions@4.12:", when="@12.1: ^python@:3.12", type=("build", "run"))

    # Historical dependencies
    depends_on("py-setuptools", when="@:10", type="build")
