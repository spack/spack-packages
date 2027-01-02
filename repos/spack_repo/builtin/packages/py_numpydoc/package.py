# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyNumpydoc(PythonPackage):
    """numpydoc - Numpy's Sphinx extensions"""

    homepage = "https://github.com/numpy/numpydoc"
    pypi = "numpydoc/numpydoc-0.6.0.tar.gz"

    license("BSD-2-Clause")

    version("1.11.0", sha256="26db0adaac8087e98da05c86b11198defd962aef7c21f4dffd2703c8c6eb4187")
    version("1.5.0", sha256="b0db7b75a32367a0e25c23b397842c65e344a1206524d16c8069f0a1c91b5f4c")
    version("1.1.0", sha256="c36fd6cb7ffdc9b4e165a43f67bf6271a7b024d0bb6b00ac468c9e2bfc76448e")
    version("0.6.0", sha256="1ec573e91f6d868a9940d90a6599f3e834a2d6c064030fbe078d922ee21dcfa1")

    depends_on("python@3.10:", when="@1.10:", type=("build", "run"))
    depends_on("py-setuptools@64:", when="@1.11:", type="build")
    depends_on("py-setuptools@61.2:", when="@1.6:", type="build")
    depends_on("py-setuptools", type="build")
    depends_on("py-setuptools-scm@8:", when="@1.11:", type="build")
    depends_on("py-sphinx@6:", when="@1.7:", type=("build", "run"))
    depends_on("py-sphinx@4.2:", when="@1.5:", type=("build", "run"))
    depends_on("py-sphinx@1.6.5:", when="@1.1.0", type=("build", "run"))
    depends_on("py-sphinx@1.0.1:1.6.7", when="@0.6.0", type=("build", "run"))
    depends_on("py-jinja2@2.10:", when="@1.3.0:", type=("build", "run"))
    depends_on("py-tomli@1.1:", when="@1.6: ^python@:3.10", type=("build", "run"))
    depends_on("py-jinja2@2.3:", when="@1.1.0", type=("build", "run"))
