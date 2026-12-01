# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPortend(PythonPackage):
    """TCP port monitoring and discovery"""

    homepage = "https://github.com/jaraco/portend"
    pypi = "portend/portend-2.5.tar.gz"

    maintainers("robertexternbrink")

    license("MIT")

    version("3.2.1", sha256="aa9d40ab1f9e14bdb7d401f42210df35d017c9b97991baeb18568cedfb8c6489")
    version("2.5", sha256="19dc27bfb3c72471bd30a235a4d5fbefef8a7e31cab367744b5d87a205e7bfd9")

    depends_on("python@3.9:", when="@3.2.1:", type=("build", "run"))
    depends_on("py-setuptools@77:", when="@3.2.1:", type="build")
    depends_on("py-coherent-licensed", when="@3.2.1:", type="build")
    depends_on("py-setuptools-scm@3.4.1:+toml", when="@3:", type="build")
    depends_on("py-setuptools", type="build")
    depends_on("py-setuptools-scm@1.15.0:", type="build")
    depends_on("py-tempora@1.8:", type=("run", "build"))
    depends_on("python@2.7:", type=("run", "build"))
