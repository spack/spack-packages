# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)
from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyAbslPy(PythonPackage):
    """
    This repository is a collection of Python library code for building
    Python applications.

    The code is collected from Google's own Python code base, and has been
    extensively tested and used in production.
    """

    homepage = "https://abseil.io/docs/python/"
    pypi = "absl_py/absl_py-2.5.0.tar.gz"
    git = "https://github.com/abseil/abseil-py.git"

    maintainers("robertexternbrink")

    license("Apache-2.0")

    version("2.5.1", sha256="286e71c82c1a38e75bbcf185f9b37d0305ad7786535107cb49bf4df9ff2e1f95")
    version("2.5.0", sha256="0c996f25c0490700fadabe6351630f6111534fa0ae252cc6d2014ea3b141135f")
    version("1.4.0", sha256="d2c244d01048ba476e7c080bd2c6df5e141d211de80223460d5b3b8a2a58433d")
    version("1.2.0", sha256="f568809938c49abbda89826223c992b630afd23c638160ad7840cfe347710d97")
    version("1.1.0", sha256="3aa39f898329c2156ff525dfa69ce709e42d77aab18bf4917719d6f260aa6a08")
    version("0.13.0", sha256="6953272383486044699fd0e9f00aad167a27e08ce19aae66c6c4b10e7e767793")
    version("0.12.0", sha256="b44f68984a5ceb2607d135a615999b93924c771238a63920d17d3387b0d229d5")
    version("0.11.0", sha256="673cccb88d810e5627d0c1c818158485d106f65a583880e2f730c997399bcfa7")
    version("0.10.0", sha256="b20f504a7871a580be5268a18fbad48af4203df5d33dbc9272426cb806245a45")
    version("0.7.1", sha256="b943d1c567743ed0455878fcd60bc28ac9fae38d129d1ccfad58079da00b8951")
    version("0.7.0", sha256="8718189e4bd6013bf79910b9d1cb0a76aecad8ce664f78e1144980fabdd2cd23")
    version("0.1.6", sha256="02c577d618a8bc0a2a5d1a51f160d3649745d7a2516d87025322f46ac1391a22")

    with default_args(type="build"):
        depends_on("py-hatchling@1.26:", when="@2.3:")

        # Historical dependencies
        depends_on("py-setuptools", when="@:2.2")

    with default_args(type=("build", "run")):
        depends_on("python@3.10:", when="@2.4:")
        depends_on("python@3.6:", when="@1:")

        # Historical dependencies
        depends_on("py-six", type=("build", "run"), when="@0")

    def url_for_version(self, version):
        if self.spec.satisfies("@2.2:"):
            name = "absl_py"
        else:
            name = "absl-py"
        return f"https://files.pythonhosted.org/packages/source/{name[0]}/{name}/{name}-{version}.tar.gz"
