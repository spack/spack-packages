# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyCssselect2(PythonPackage):
    """
    cssselect2 is a straightforward implementation of CSS4 Selectors for markup
    documents (HTML, XML, etc.) that can be read by ElementTree-like parsers
    (including cElementTree, lxml, html5lib, etc.)
    """

    homepage = "https://github.com/Kozea/cssselect2"
    pypi = "cssselect2/cssselect2-0.7.0.tar.gz"

    maintainers("robertexternbrink")

    version("0.10.1", sha256="83b0d820ef589dabaf693289b647c2f5b410f76d285f56deba911ffa75a7b9d1")
    version("0.7.0", sha256="1ccd984dab89fc68955043aca4e1b03e0cf29cad9880f6e28e3ba7a74b14aa5a")
    depends_on("python@3.7:", type=("build", "run"))
    depends_on("python@3.9:", when="@0.8:", type=("build", "run"))
    depends_on("python@3.10:", when="@0.9:", type=("build", "run"))
    depends_on("py-flit-core@3.2:4", when="@0.10:", type="build")
    depends_on("py-flit-core@3.2:3", when="@:0.9", type="build")
    depends_on("py-tinycss2", type=("build", "run"))
    depends_on("py-webencodings", type=("build", "run"))
