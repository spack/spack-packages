# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyJellyfish(PythonPackage):
    """a library for doing approximate and phonetic matching of strings."""

    homepage = "https://codeberg.org/jpt/jellyfish"
    pypi = "jellyfish/jellyfish-0.6.1.tar.gz"

    maintainers("robertexternbrink")

    license("MIT")

    version("1.3.0", sha256="fd77ba8e1c9835d2c56b11bde6765380cbcac333037974c4ba4b60092c383212")
    version("0.6.1", sha256="5104e45a2b804b48a46a92a5e6d6e86830fe60ae83b1da32c867402c8f4c2094")
    version("0.5.6", sha256="887a9a49d0caee913a883c3e7eb185f6260ebe2137562365be422d1316bd39c9")

    depends_on("c", type="build")  # generated

    depends_on("python@3.11:", when="@1.3:", type=("build", "run"))
    depends_on("py-maturin@0.14:1", when="@1:", type="build")
    depends_on("rust@1.85:", when="@1.3:", type="build")
    depends_on("py-setuptools", when="@:0", type="build")
