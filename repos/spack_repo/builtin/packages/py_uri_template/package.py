# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyUriTemplate(PythonPackage):
    """RFC 6570 URI Template Processor."""

    homepage = "https://github.com/plinss/uri_template"
    pypi = "uri_template/uri_template-1.2.0.tar.gz"

    maintainers("robertexternbrink")

    license("MIT")

    version(
        "1.3.0",
        sha256="0e00f8eb65e18c7de20d595a14336e9f337ead580c70934141624b6d1ffdacc7",
        url="https://files.pythonhosted.org/packages/source/u/uri-template/uri-template-1.3.0.tar.gz",
    )
    version("1.2.0", sha256="934e4d09d108b70eb8a24410af8615294d09d279ce0e7cbcdaef1bd21f932b06")

    depends_on("python@3.7:", when="@1.3:", type=("build", "run"))
    depends_on("py-setuptools-scm", when="@1.3:", type="build")
    depends_on("py-setuptools", type="build")
