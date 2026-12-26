# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyParmed(PythonPackage):
    """ParmEd is a general tool for aiding in investigations of
    biomolecular systems using popular molecular simulation
    packages, like Amber, CHARMM, and OpenMM written in
    Python."""

    homepage = "https://parmed.github.io/ParmEd/html/index.html"
    pypi = "ParmEd/ParmEd-3.4.3.tar.gz"

    maintainers("CISSSCO")

    license("LGPL-2.1-or-later AND MIT", when="@4:", checked_by="CISSSCO")
    license("MIT", when="@:3")

    version("4.3.1", sha256="1f26bfcad2d9e1344fda343fe0199fd36ae9a02f64669010bf47e30f9ce0918c")
    version("3.4.3", sha256="90afb155e3ffe69230a002922b28968464126d4450059f0bd97ceca679c6627c")

    depends_on("cxx", type="build")  # generated

    depends_on("python@3.8:", when="@4:", type=("build", "run"))
    depends_on("python@2.7:", when="@:3", type=("build", "run"))
    depends_on("py-setuptools", type="build")

    def url_for_version(self, version):
        name = "parmed" if version >= Version("4.0.0") else "ParmEd"
        return f"https://files.pythonhosted.org/packages/source/P/ParmEd/{name}-{version}.tar.gz"
