# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyAlembic(PythonPackage):
    """Alembic is a database migrations tool."""

    pypi = "alembic/alembic-1.0.7.tar.gz"

    maintainers("robertexternbrink")

    license("MIT")

    version("1.20.1", sha256="83490def1f723413db5096591f7609ac52544805be93849170088ed04f5a2e0b")
    version("1.16.5", sha256="a88bb7f6e513bd4301ecf4c7f2206fe93f9913f9b48dac3b78babde2d6fe765e")
    version("1.5.5", sha256="df0028c19275a2cff137e39617a39cdcdbd1173733b87b6bfa257b7c0860213b")
    version("1.0.7", sha256="16505782b229007ae905ef9e0ae6e880fddafa406f086ac7d442c1aaf712f8c2")

    depends_on("python@2.7:2.8,3.6:", type=("build", "run"))
    depends_on("python@3.9:", type=("build", "run"), when="@1.15:")
    depends_on("python@3.10:", type=("build", "run"), when="@1.17:")

    depends_on("py-setuptools", type="build")
    depends_on("py-setuptools@77.0.3:", type="build", when="@1.16:")

    depends_on("py-sqlalchemy@2.0:", type=("build", "run"), when="@1.20:")
    depends_on("py-sqlalchemy@1.4.0:", type=("build", "run"), when="@1.16:")
    depends_on("py-sqlalchemy@1.3.0:", type=("build", "run"), when="@1.5:")
    depends_on("py-sqlalchemy@1.1.0:", type=("build", "run"), when="@:1.4")
    depends_on("py-mako", type=("build", "run"))
    depends_on("py-typing-extensions@4.12:", type=("build", "run"), when="@1.16:")
    depends_on("py-tomli", type=("build", "run"), when="@1.16: ^python@:3.10")

    depends_on("py-python-dateutil", type=("build", "run"), when="@:1.5")
    depends_on("py-python-editor@0.3:", type=("build", "run"), when="@:1.5")
