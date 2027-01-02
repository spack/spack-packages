# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyHacking(PythonPackage):
    """OpenStack Hacking Guideline Enforcement."""

    homepage = "https://docs.openstack.org/hacking/latest/"
    pypi = "hacking/hacking-1.1.0.tar.gz"

    version("8.1.0", sha256="3c78cec7c5a4abb4909a5252d66ab93e9b306b21ad86657e2c203c78b522431f")
    version("1.1.0", sha256="23a306f3a1070a4469a603886ba709780f02ae7e0f1fc7061e5c6fb203828fee")

    depends_on("python@3.10:", type=("build", "run"), when="@8:")
    depends_on("py-setuptools", type="build")
    depends_on("py-pbr@6.1.1:", type="build", when="@8.1:")
    depends_on("py-flake8@7.3", type=("build", "run"), when="@8:")
