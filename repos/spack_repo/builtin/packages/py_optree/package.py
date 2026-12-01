# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyOptree(PythonPackage):
    """Optimized PyTree Utilities."""

    homepage = "https://github.com/metaopt/optree"
    pypi = "optree/optree-0.10.0.tar.gz"

    maintainers("robertexternbrink")

    license("Apache-2.0")

    version("0.20.0", sha256="c7403eb0f2b2a060a97803a8f52904212df85ed6cff4b0eeed9cc6e38c2cf88d")
    version("0.10.0", sha256="dc7e8880f997365083191784d141c790833877af71aec8825c7f2b7f7f43c98e")

    depends_on("cxx", type="build")  # generated

    depends_on("cmake@3.11:", type="build")
    depends_on("cmake@3.18:", when="@0.13:", type="build")
    depends_on("python", type=("build", "link", "run"))
    depends_on("python@3.8:", when="@0.14:", type=("build", "link", "run"))
    depends_on("python@3.9:", when="@0.16:", type=("build", "link", "run"))
    depends_on("py-setuptools", type="build")
    depends_on("py-setuptools@77:", when="@0.16:", type="build")
    depends_on("py-pybind11", type=("build", "link"))
    depends_on("py-pybind11@2.12:", when="@0.13:", type=("build", "link"))
    depends_on("py-typing-extensions@4:", type=("build", "run"))
    depends_on("py-typing-extensions@4.5:", when="@0.12:", type=("build", "run"))
    depends_on("py-typing-extensions@4.6:", when="@0.16:", type=("build", "run"))
    depends_on("py-typing-extensions@4.12:", when="@0.18: ^python@3.13:", type=("build", "run"))
    depends_on("py-typing-extensions@4.10:", when="@0.20:", type=("build", "run"))
    depends_on("py-typing-extensions@4.14:", when="@0.20: ^python@3.15:", type=("build", "run"))
