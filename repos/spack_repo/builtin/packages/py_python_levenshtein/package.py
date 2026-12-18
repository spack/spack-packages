# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPythonLevenshtein(PythonPackage):
    """Python extension for computing string edit distances and
    similarities."""

    homepage = "https://github.com/ztane/python-Levenshtein"
    pypi = "python-levenshtein/python_levenshtein-0.28.0.tar.gz"

    license("GPL-2.0-or-later")

    version("0.28.0", sha256="bc82fb336ddc11e6992eb72a9deb38f5ce26fcedf960f1aca293548b1fe28813")
    version("0.12.0", sha256="033a11de5e3d19ea25c9302d11224e1a1898fe5abd23c61c7c360c25195e3eb1")

    depends_on("c", when="@:0.12", type="build")
    depends_on("python@3.11:", when="@0.28:", type=("build", "run"))
    depends_on("py-levenshtein@=0.28.0", when="@=0.28.0", type=("build", "run"))

    depends_on("py-setuptools", type="build")

    def url_for_version(self, version):
        if version < Version("0.26.0"):
            return f"https://files.pythonhosted.org/packages/source/p/python-Levenshtein/python-Levenshtein-{version}.tar.gz"
        return super().url_for_version(version)
