# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PySemver(PythonPackage):
    """A Python module for semantic versioning.
    Simplifies comparing versions."""

    homepage = "https://semver.org/"
    pypi = "semver/semver-2.8.1.tar.gz"

    maintainers("robertexternbrink")

    license("BSD-3-Clause")

    version("3.2.0", sha256="adf2c822d2d8908a1dce0121da7da6511851fbd33080e61da8d2ba1e0677e8f3")
    version("3.0.4", sha256="afc7d8c584a5ed0a11033af086e8af226a9c0b206f313e0301f8dd7b6b589602")
    version("3.0.1", sha256="9ec78c5447883c67b97f98c3b6212796708191d22e4ad30f4570f840171cbce1")
    version("2.8.1", sha256="5b09010a66d9a3837211bb7ae5a20d10ba88f8cb49e92cb139a69ef90d5060d8")

    depends_on("python@3.10:", when="@3.1:", type=("build", "run"))
    depends_on("py-setuptools@61:", when="@3.0.3:", type="build")
    depends_on("py-setuptools@77.0.3:", when="@3.1.1:", type="build")
    depends_on("py-setuptools", type="build")
    depends_on("py-setuptools-scm", when="@3:", type="build")
