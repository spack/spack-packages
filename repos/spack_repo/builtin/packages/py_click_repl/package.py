# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)
from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyClickRepl(PythonPackage):
    """Subcommand REPL for click apps"""

    homepage = "https://github.com/click-contrib/click-repl"
    pypi = "click-repl/click-repl-0.1.6.tar.gz"

    maintainers("robertexternbrink")

    license("MIT")

    version(
        "0.4.1",
        sha256="c32a1cf6f95e5bd6e92076f81ce24eafd33f2f0ffb0135887e335b8e446d1c0b",
        url="https://files.pythonhosted.org/packages/source/c/click-repl/click_repl-0.4.1.tar.gz",
    )
    version("0.2.0", sha256="cd12f68d745bf6151210790540b4cb064c7b13e571bc64b6957d98d120dacfd8")
    version("0.1.6", sha256="b9f29d52abc4d6059f8e276132a111ab8d94980afe6a5432b9d996544afa95d5")

    depends_on("python@3.0:", type=("build", "run"))
    depends_on("python@3.6:", when="@0.3:", type=("build", "run"))
    depends_on("python@3.9:", when="@0.4:", type=("build", "run"))
    depends_on("py-click", type=("build", "run"))
    depends_on("py-click@7:", when="@0.3:", type=("build", "run"))
    depends_on("py-click@:8", when="@0.4:", type=("build", "run"))
    depends_on("py-prompt-toolkit", type=("build", "run"))
    depends_on("py-prompt-toolkit@3.0.36:", when="@0.3:", type=("build", "run"))
    depends_on("py-six", when="@:0.2", type=("build", "run"))
    depends_on("py-typing-extensions@4.7:", when="@0.4:", type=("build", "run"))
    depends_on("py-setuptools", type="build")
