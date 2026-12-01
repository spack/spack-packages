# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyFreezegun(PythonPackage):
    """FreezeGun is a library that allows your Python tests to travel
    through time by mocking the datetime module."""

    homepage = "https://github.com/spulec/freezegun"
    pypi = "freezegun/freezegun-0.3.12.tar.gz"

    maintainers("robertexternbrink")

    license("Apache-2.0")

    version("1.5.5", sha256="ac7742a6cc6c25a2c35e9292dfd554b897b517d2dec26891a2e8debf205cb94a")
    version("0.3.12", sha256="2a4d9c8cd3c04a201e20c313caf8b6338f1cfa4cda43f46a94cc4a9fd13ea5e7")

    depends_on("python@3.8:", when="@1.5.2:", type=("build", "run"))
    depends_on("py-setuptools", type="build")
    depends_on("py-wheel", when="@0.3.13:", type="build")
    depends_on("py-six", when="@:0", type=("build", "run"))
    depends_on("py-python-dateutil@2:", when="@:0", type=("build", "run"))
    depends_on("py-python-dateutil@2.7:", when="@1:", type=("build", "run"))
