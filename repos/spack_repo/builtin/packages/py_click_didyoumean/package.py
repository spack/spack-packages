# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)
from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyClickDidyoumean(PythonPackage):
    """Enable git-like did-you-mean feature in click"""

    homepage = "https://github.com/click-contrib/click-didyoumean"
    pypi = "click-didyoumean/click-didyoumean-0.0.3.tar.gz"

    maintainers("robertexternbrink")

    license("MIT")

    version(
        "0.3.1",
        sha256="4f82fdff0dbe64ef8ab2279bd6aa3f6a99c3b28c05aa09cbfc07c9d7fbb5a463",
        url="https://files.pythonhosted.org/packages/source/c/click-didyoumean/click_didyoumean-0.3.1.tar.gz",
    )
    version("0.0.3", sha256="112229485c9704ff51362fe34b2d4f0b12fc71cc20f6d2b3afabed4b8bfa6aeb")

    depends_on("python@3.0:", type=("build", "run"))
    depends_on("python@3.6.2:3", when="@0.1:0.3.0", type=("build", "run"))
    depends_on("python@3.6.2:", when="@0.3.1:", type=("build", "run"))
    depends_on("py-click", type=("build", "run"))
    depends_on("py-click@8.0.1:8", when="@0.1:0.2", type=("build", "run"))
    depends_on("py-click@7:", when="@0.3:", type=("build", "run"))
    depends_on("py-setuptools", when="@:0.0.3", type="build")
    depends_on("py-poetry-core@1:", when="@0.1:", type="build")
