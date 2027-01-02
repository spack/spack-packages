# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyWordcloud(PythonPackage):
    """A little word cloud generator in Python."""

    homepage = "https://github.com/amueller/word_cloud"
    pypi = "wordcloud/wordcloud-1.8.1.tar.gz"

    license("MIT")

    version("1.9.6", sha256="df17c468ff903bd0aba4f87c6540745d13a4931220dd4937cb363ad85a4771b9")
    version("1.8.1", sha256="e6ef771aac17c1cf8558c8d5ef025796184066d7b78f8118aefe011fb0d22952")

    depends_on("c", type="build")  # generated

    depends_on("python@3.9:", when="@1.9.5:", type=("build", "run"))
    depends_on("py-setuptools", type="build")
    depends_on("py-setuptools-scm", when="@1.9.3:", type="build")
    depends_on("py-cython@0.29.33:", when="@1.9.3:", type="build")
    depends_on("py-numpy@2:", when="@1.9.5:", type="build")
    depends_on("py-numpy@1.19.3:", when="@1.9.6:", type=("build", "run"))
    depends_on("py-numpy@1.6.1:", type=("build", "run"))
    depends_on("pil", type=("build", "run"))
    depends_on("py-matplotlib", type=("build", "run"))
