# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyCatkinPkg(PythonPackage):
    """Library for retrieving information about catkin packages."""

    homepage = "https://wiki.ros.org/catkin_pkg"
    pypi = "catkin-pkg/catkin_pkg-0.4.23.tar.gz"

    version("1.1.1", sha256="475ddad4fd5c50f6b20a07af57e3376cf7ac9667ab3a0e170134cb8e2071aab9")
    version("0.4.23", sha256="28ee181cca827c0aabf9397351f58a97e1475ca5ac7c106a5916e3ee191cd3d0")

    depends_on("python@3.6:", when="@1:", type=("build", "run"))
    depends_on("py-setuptools", type="build")
    depends_on("py-setuptools", when="@:1.1.0", type="run")
    depends_on("py-docutils", type=("build", "run"))
    depends_on("py-packaging", when="@1.1:", type=("build", "run"))
    depends_on("py-python-dateutil", type=("build", "run"))
    depends_on("py-pyparsing", type=("build", "run"))
