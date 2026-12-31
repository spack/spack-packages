# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyCmd2(PythonPackage):
    """Build interactive, scriptable command-line applications in Python."""

    homepage = "https://github.com/python-cmd2/cmd2"
    pypi = "cmd2/cmd2-4.4.5.tar.gz"

    license("MIT")

    version("4.4.5", sha256="b521aaf09b3c46c7eabfb4208369aa27f5d8c8cf819b0b830427b78f53ac7d0e")

    depends_on("python@3.11:", type=("build", "run"))
    depends_on("py-build@1.3.0:", type="build")
    depends_on("py-setuptools@80.8.0:", type="build")
    depends_on("py-setuptools-scm@9.2.1:", type="build")
    depends_on("py-prompt-toolkit@3.0.53:", type=("build", "run"))
    depends_on("py-pyperclip@1.8.2:", type=("build", "run"))
    depends_on("py-rich@15.0.0:", type=("build", "run"))
    depends_on("py-rich-argparse@1.7.2:", type=("build", "run"))
