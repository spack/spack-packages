# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyCattrs(PythonPackage):
    """An open source Python library for structuring and unstructuring data."""

    homepage = "https://github.com/python-attrs/cattrs"
    pypi = "cattrs/cattrs-22.2.0.tar.gz"

    license("MIT")

    version("26.2.1", sha256="679132bfdc225c5ee40c024fc42519954767c387f950dc6751946c586bccdc6d")
    version("22.2.0", sha256="f0eed5642399423cf656e7b66ce92cdc5b963ecafd041d1b24d136fdde7acf6d")

    depends_on("python@3.7:", type=("build", "run"))
    depends_on("python@3.10:", when="@26:", type=("build", "run"))
    depends_on("py-poetry-core@1.1.0:", type="build", when="@:22")
    depends_on("py-hatchling", when="@23.2:", type="build")
    depends_on("py-hatch-vcs", when="@23.2:", type="build")

    depends_on("py-attrs@20:", type=("build", "run"))
    depends_on("py-attrs@25.4:", when="@26:", type=("build", "run"))
    depends_on("py-typing-extensions", when="^python@:3.7", type=("build", "run"))
    depends_on("py-typing-extensions@4.14:", when="@26:", type=("build", "run"))
    depends_on("py-exceptiongroup", when="^python@:3.10", type=("build", "run"))
    depends_on("py-exceptiongroup@1.1.1:", when="@23.2: ^python@:3.10", type=("build", "run"))
