# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)
from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PySphinxcontribJsmath(PythonPackage):
    """A sphinx extension which renders display math in HTML via JavaScript."""

    homepage = "http://sphinx-doc.org/"
    pypi = "sphinxcontrib-jsmath/sphinxcontrib-jsmath-1.0.1.tar.gz"

    maintainers("robertexternbrink")

    # 'sphinx' requires 'sphinxcontrib-jsmath' at build-time, but
    # 'sphinxcontrib-jsmath' requires 'sphinx' at run-time. Don't bother trying to
    # import any modules.
    import_modules: List[str] = []

    license("BSD-2-Clause")

    version("2.0.0", sha256="551f780cf9687f9c3c74f0cf9f18aca06e0d6958853453f3803fe4d357c5b924")
    version("1.0.1", sha256="a9925e4a4587247ed2191a22df5f6970656cb8ca2bd6284309578f2153e0c4b8")

    depends_on("python@3.5:", type=("build", "run"))
    depends_on("python@3.9:", when="@2:", type=("build", "run"))
    depends_on("py-setuptools", when="@:1", type="build")
    depends_on("py-flit-core@3.7:", when="@2:", type="build")

    def url_for_version(self, version):
        name = "sphinxcontrib_jsmath" if version >= Version("2.0.0") else "sphinxcontrib-jsmath"
        return (
            "https://files.pythonhosted.org/packages/source/s/sphinxcontrib-jsmath/"
            f"{name}-{version}.tar.gz"
        )
