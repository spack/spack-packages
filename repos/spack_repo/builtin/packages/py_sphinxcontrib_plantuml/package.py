# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PySphinxcontribPlantuml(PythonPackage):
    """PlantUML for Sphinx."""

    homepage = "https://github.com/sphinx-contrib/plantuml/"
    pypi = "sphinxcontrib-plantuml/sphinxcontrib_plantuml-0.31.tar.gz"

    maintainers("greenc-FNAL", "knoepfel", "marcpaterno")

    license("BSD-2-Clause", checked_by="greenc-FNAL")

    version("0.31", sha256="fd74752f8ea070e641c3f8a402fccfa1d4a4056e0967b56033d2a76282d9f956")
    version(
        "0.30",
        sha256="2a1266ca43bddf44640ae44107003df4490de2b3c3154a0d627cfb63e9a169bf",
        url=" https://files.pythonhosted.org/packages/source/s/sphinxcontrib-plantuml/sphinxcontrib-plantuml-0.31.tar.gz",
    )

    depends_on("py-setuptools", type="build")

    depends_on("plantuml", type=("build", "run"))
    depends_on("py-sphinx@1.6:", type=("build", "run"))
