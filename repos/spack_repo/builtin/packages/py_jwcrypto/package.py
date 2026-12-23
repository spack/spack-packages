# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyJwcrypto(PythonPackage):
    """
    JWCrypto is an implementation of the Javascript Object Signing and Encryption (JOSE)
    Web Standards as they are being developed in the JOSE IETF Working Group and related
    technology.

    JWCrypto uses the Cryptography package for all the crypto functions.
    """

    homepage = "https://jwcrypto.readthedocs.io/en/latest/"
    pypi = "jwcrypto/jwcrypto-1.5.4.tar.gz"
    git = "https://github.com/latchset/jwcrypto"

    maintainers("jeremyfix")

    license("LGPL-3.0-or-later")

    version("1.6.4", sha256="dfa8f1dba22455603b9edda1ef3c07e0a2ac7e2059b4b8ca05b1830a29b7eb9e")
    version(
        "1.5.4",
        sha256="0815fbab613db99bad85691da5f136f8860423396667728a264bcfa6e1db36b0",
        deprecated=True,
    )

    depends_on("py-setuptools", when="@:1.5.6", type="build")
    depends_on("py-hatchling", when="@1.5.7:", type="build")

    depends_on("python@3.8:", type=("build", "run"))
    depends_on("python@3.9:", when="@1.6:", type=("build", "run"))
    depends_on("py-cryptography@3.4:", type=("build", "run"))
    depends_on("py-cryptography@39:", when="@1.5.8:", type=("build", "run"))
    depends_on("py-typing-extensions@4.5:", type=("build", "run"))
