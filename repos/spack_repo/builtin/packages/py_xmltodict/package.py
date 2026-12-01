# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyXmltodict(PythonPackage):
    """xmltodict is a Python module that makes working with XML feel like
    you are working with JSON."""

    homepage = "https://github.com/martinblech/xmltodict"
    pypi = "xmltodict/xmltodict-0.12.0.tar.gz"

    maintainers("robertexternbrink")

    license("MIT")

    version("1.0.4", sha256="6d94c9f834dd9e44514162799d344d815a3a4faec913717a9ecbfa5be1bb8e61")
    version(
        "0.12.0",
        sha256="50d8c638ed7ecb88d90561beedbf720c9b4e851a9fa6c47ebd64e99d166d8a21",
        deprecated=True,
    )

    depends_on("py-setuptools@77.0.3:", when="@1.0.3:", type="build")
    depends_on("py-setuptools@61:", when="@1.0.1:1.0.2", type="build")
    depends_on("py-wheel", when="@1.0.1:1.0.2", type="build")
    depends_on("py-setuptools", type="build")
    depends_on("python@3.9:", when="@0.15.1:", type=("build", "run"))
    depends_on("python@2.7:2.8,3.4:", type=("build", "run"))
