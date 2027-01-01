# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyJsondiff(PythonPackage):
    """Diff JSON and JSON-like structures in Python."""

    homepage = "https://github.com/ZoomerAnalytics/jsondiff"
    pypi = "jsondiff/jsondiff-1.2.0.tar.gz"

    license("MIT")

    version("2.2.1", sha256="658d162c8a86ba86de26303cd86a7b37e1b2c1ec98b569a60e2ca6180545f7fe")
    version("1.2.0", sha256="34941bc431d10aa15828afe1cbb644977a114e75eef6cc74fb58951312326303")

    depends_on("python@3.8:", type=("build", "run"), when="@2.1.1:")
    depends_on("py-setuptools", type="build")
    depends_on("py-setuptools@64:", type="build", when="@2.1.1:")
    depends_on("py-setuptools-scm@8:", type="build", when="@2.1.1:")
    depends_on("py-pyyaml", type=("build", "run"), when="@2.1.1:")
