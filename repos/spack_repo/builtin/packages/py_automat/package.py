# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyAutomat(PythonPackage):
    """Self-service finite-state machines for the programmer on the go."""

    homepage = "https://github.com/glyph/Automat"
    pypi = "Automat/Automat-20.2.0.tar.gz"

    maintainers("robertexternbrink")

    license("MIT")

    version(
        "25.4.16",
        sha256="0017591a5477066e90d26b0e696ddc143baafd87b588cfac8100bc6be9634de0",
        url="https://files.pythonhosted.org/packages/source/a/automat/automat-25.4.16.tar.gz",
    )
    version("20.2.0", sha256="7979803c74610e11ef0c0d68a2942b152df52da55336e0c9d58daf1831cbdf33")

    depends_on("py-setuptools", type="build")
    depends_on("py-setuptools@35.0.2:", when="@24.8:", type="build")
    depends_on("py-setuptools-scm", type="build")
    depends_on("py-m2r", when="@:24.7", type="build")
    depends_on("py-wheel@0.29:", when="@24.8:", type="build")
    depends_on("py-hatch-vcs", when="@25.4.16:", type="build")

    depends_on("python@3.9:", when="@25.4.16:", type=("build", "run"))
    depends_on("py-attrs@19.2.0:", when="@:24.7", type=("build", "run"))
    depends_on("py-six", when="@:24.7", type=("build", "run"))
    depends_on("py-typing-extensions", when="@24.8: ^python@:3.9", type=("build", "run"))
