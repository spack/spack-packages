# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyOverpy(PythonPackage):
    """A Python Wrapper to access the Overpass API."""

    homepage = "https://github.com/DinoTools/python-overpy"
    pypi = "overpy/overpy-0.4.tar.gz"

    license("MIT")

    version("0.7", sha256="f6df5073de0cc1f63aed6d2632140f98c3d91fa3a2e3bef1bcfaa6225500f364")
    version("0.4", sha256="6e5bfcd9368f0c33a5d7615b18dbcac18444157f447639287c6743aa2de8964d")
    version("0.3.1", sha256="3c6f6afe262ccf50c983617fc4ec5f381c2e1f6391aa974fbcc39203802bc3ff")

    depends_on("py-setuptools", type="build")
    depends_on("py-pytest-runner", type="build", when="@:0.6")
    depends_on("python@3.6:", type=("build", "run"), when="@0.6:")
    depends_on("python@2.7:2.8,3.2:", type=("build", "run"))
