# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyAutomat(PythonPackage):
    """Self-service finite-state machines for the programmer on the go."""

    homepage = "https://github.com/glyph/Automat"
    pypi = "Automat/Automat-20.2.0.tar.gz"

    license("MIT")

    version("25.4.16", sha256="0017591a5477066e90d26b0e696ddc143baafd87b588cfac8100bc6be9634de0")
    version("24.8.1", sha256="b34227cf63f6325b8ad2399ede780675083e439b20c323d376373d8ee6306d88")
    version("22.10.0", sha256="e56beb84edad19dcc11d30e8d9b895f75deeb5ef5e96b84a467066b3b84bb04e")
    with default_args(deprecated=True):
        version(
            "20.2.0", sha256="7979803c74610e11ef0c0d68a2942b152df52da55336e0c9d58daf1831cbdf33"
        )

    depends_on("python@3.8:", type=("build", "run"), when="@24.8.1:")
    depends_on("python@3.9:", type=("build", "run"), when="@25.4.16:")

    depends_on("py-setuptools", type="build")
    depends_on("py-setuptools@35.0.2:", type="build", when="@24.8.1:")
    depends_on("py-wheel@0.29.0:", type="build", when="@24.8.1:")
    depends_on("py-setuptools-scm", type="build")
    depends_on("py-hatch-vcs", type="build", when="@25.4.16:")
    depends_on("py-m2r", type="build", when="@:20")

    # When adding the next tagged release beyon 25.4.16, Python 3.9
    # will be dropped, and so will all the runtime dependencies.

    depends_on("py-attrs@19.2.0:", type=("build", "run"), when="@:22")
    depends_on("py-six", type=("build", "run"), when="@:22")
    depends_on("py-typing-extensions", type=("build", "run"), when="@24.8.1: ^python@:3.9")

    def url_for_version(self, version):
        if version >= Version("24.8.1"):
            name = "automat"
        else:
            name = "Automat"
        return f"https://files.pythonhosted.org/packages/source/{name[0]}/{name}/{name}-{version}.tar.gz"
