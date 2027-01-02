# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyLevenshtein(PythonPackage):
    """Native Python extension for string edit distances and similarities."""

    homepage = "https://github.com/rapidfuzz/Levenshtein"
    pypi = "levenshtein/levenshtein-0.28.0.tar.gz"

    license("GPL-2.0-or-later")

    version("0.28.0", sha256="3a465bccb3baf0de3d12a06ea260c0eac7d806170106db58d42489757f4d0c0c")

    depends_on("python@3.11:", type=("build", "run"))
    depends_on("py-rapidfuzz@4", type=("build", "run"))

    with default_args(type="build"):
        depends_on("c")
        depends_on("cxx")
        depends_on("cmake@3.15:")
        depends_on("ninja")
        depends_on("py-scikit-build-core@0.11:")
        depends_on("rapidfuzz-cpp@4")
