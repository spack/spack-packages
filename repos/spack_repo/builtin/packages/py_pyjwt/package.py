# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPyjwt(PythonPackage):
    """JSON Web Token implementation in Python"""

    homepage = "https://github.com/jpadilla/pyjwt"
    pypi = "PyJWT/PyJWT-1.7.1.tar.gz"

    license("MIT")

    version("2.15.1", sha256="4f259e80cdfb6b3fc18a7de51fd1ef9ec79652f25019bae68975ca2468a34df8")
    with default_args(deprecated=True):
        version(
            "2.13.0", sha256="41571c89ca91598c79e8ef18a2d07367d4810fbbd6f637794879baf1b7703423"
        )
        version(
            "2.10.1", sha256="3cc5772eb20009233caf06e9d8a0577824723b44e6648ee0a2aedb6cf9381953"
        )
        version("2.4.0", sha256="d42908208c699b3b973cbeb01a969ba6a96c821eefb1c5bfe4c390c01d67abba")
        version("2.1.0", sha256="fba44e7898bbca160a2b2b501f492824fc8382485d3a6f11ba5d0c1937ce6130")
    version("1.7.1", sha256="8d59a976fb773f3e6a39c85636357c4f0e242707394cadadd9814f5cbaa20e96")

    variant(
        "crypto", default=False, description="Build with cryptography support", when="@:2.0,2.4:"
    )

    depends_on("python@2.7:2.8,3.4:", type=("build", "run"))
    depends_on("python@3.6:", when="@2.1.0:", type=("build", "run"))
    depends_on("python@3.9:", when="@2.10:", type=("build", "run"))
    depends_on("py-setuptools@77.0.3:", type="build", when="@2.13:")
    depends_on("py-setuptools", type="build")
    depends_on("py-cryptography@3.3.1:", when="+crypto", type=("build", "run"))
    depends_on("py-cryptography@1.4:", when="+crypto", type=("build", "run"))
    depends_on("py-cryptography@3.3.1:", when="@2.4:+crypto", type=("build", "run"))
    depends_on("py-cryptography@3.4:", when="@2.6:+crypto", type=("build", "run"))
    depends_on("py-typing-extensions@4:", type=("build", "run"), when="@2.13: ^python@:3.10")

    def url_for_version(self, version):
        url = "https://files.pythonhosted.org/packages/source/P/PyJWT/{}-{}.tar.gz"
        name = "pyjwt" if version >= Version("2.9") else "PyJWT"
        return url.format(name, version)
