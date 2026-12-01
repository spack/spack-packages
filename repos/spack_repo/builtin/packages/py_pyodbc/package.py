# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPyodbc(PythonPackage):
    """A Python DB API 2 module for ODBC. This project provides an up-to-date,
    convenient interface to ODBC using native data types like datetime and
    decimal."""

    homepage = "https://github.com/mkleehammer/pyodbc"
    pypi = "pyodbc/pyodbc-4.0.26.tar.gz"

    maintainers("robertexternbrink")

    license("MIT-0")

    version("5.5.0", sha256="7a78873cac66b2857bf490a24a3e3aada24f839534e97c67e177f691e7d701ac")
    version("4.0.26", sha256="e52700b5d24a846483b5ab80acd9153f8e593999c9184ffea11596288fb33de3")

    depends_on("cxx", type="build")  # generated

    depends_on("python@2.7:2.8,3.4:", type=("build", "link", "run"))
    depends_on("python@3.11:", when="@5.4:", type=("build", "link", "run"))
    depends_on("py-setuptools", type="build")
    depends_on("unixodbc")
