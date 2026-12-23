# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyTypeguard(PythonPackage):
    """
    Run-time type checker for Python.
    """

    homepage = "https://github.com/agronholm/typeguard"
    pypi = "typeguard/typeguard-2.12.1.tar.gz"

    maintainers("meyersbs")

    license("MIT")

    version("4.7.0", sha256="060e0465dd9e0429301f5f9fa6b39d53de271e9415de85461037b4631a7e6f2c")
    version("4.6.0", sha256="e7414f09111317de3e335de92cd397c5c0ca00b1cc1676de12e1d444a79b3f21")
    version("4.4.4", sha256="3a7fd2dffb705d4d0efaed4306a704c89b9dee850b688f060a8b1615a79e5f74")
    version("3.0.2", sha256="fee5297fdb28f8e9efcb8142b5ee219e02375509cd77ea9d270b5af826358d5a")
    version("2.13.3", sha256="00edaa8da3a133674796cf5ea87d9f4b4c367d77476e185e80251cc13dfbb8c4")
    version("2.12.1", sha256="c2af8b9bdd7657f4bd27b45336e7930171aead796711bc4cfc99b4731bb9d051")

    with default_args(type="build"):
        depends_on("py-setuptools@77:", when="@4.4.3:")
        depends_on("py-setuptools@64:", when="@3.0.2:")
        depends_on("py-setuptools@42:", when="@:2.13.3")

        depends_on("py-setuptools-scm@6.4:+toml", when="@3.0.2:")
        depends_on("py-setuptools-scm@3.4:+toml", when="@:2.13.3")

    with default_args(type=("build", "run")):
        depends_on("python@3.10:", when="@4.6:")
        depends_on("python@3.9:", when="@4.4.1:")
        depends_on("python@3.7.4:", when="@3.0.2:")
        depends_on("python@3.5.3:", when="@:2.13.3")

        depends_on("py-typing-extensions@4.14.0:", when="@4.4.3:")
        depends_on("py-typing-extensions@4.4.0:", when="@3.0.2: ^python@:3.10")

        # Historical dependencies
        depends_on("py-importlib-metadata@3.6:", when="@3.0.2:4.5 ^python@:3.9")
