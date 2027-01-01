# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyDeap(PythonPackage):
    """Distributed Evolutionary Algorithms in Python."""

    homepage = "https://deap.readthedocs.org/"
    pypi = "deap/deap-1.3.1.tar.gz"

    license("LGPL-3.0-or-later")

    version("1.4.4", sha256="50d4bd924fca5a16a3dba8bfdb1140a55e9c24ce50816ab4f5683d2f31c2d734")
    version("1.3.3", sha256="8772f1b0fff042d5e516b0aebac2c706243045aa7d0de8e0b8658f380181cf31")
    version("1.3.1", sha256="11f54493ceb54aae10dde676577ef59fc52d52f82729d5a12c90b0813c857a2f")

    depends_on("c", type="build", when="@:1.4.3")
    depends_on("cxx", type="build", when="@:1.4.3")

    depends_on("py-setuptools", type="build")
    # uses 2to3
    depends_on("py-setuptools@:57", type="build", when="@1.3.1")
    depends_on("py-numpy", type=("build", "run"))
    depends_on("py-moocore", type=("build", "run"), when="@1.4.4:")
