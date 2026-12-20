# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyFindpython(PythonPackage):
    """Find and inspect Python interpreters."""

    homepage = "https://github.com/frostming/findpython"
    pypi = "findpython/findpython-0.8.0.tar.gz"

    license("MIT")

    version("0.9.0", sha256="497c6b5eb13734be2542dfb6a93267946339601cbc2f1138c8cd4d40311fefe5")
    version("0.8.0", sha256="53b32264874dfa5990bd09d717819386d8db3149d89fe20f88fe1078de286bae")

    depends_on("py-pdm-backend", type="build")
    depends_on("python@3.9:", type=("build", "run"))
    depends_on("python@3.10:", when="@0.9:", type=("build", "run"))
    depends_on("py-packaging@20:", type=("build", "run"))
    depends_on("py-platformdirs@4.3.6:", type=("build", "run"))
