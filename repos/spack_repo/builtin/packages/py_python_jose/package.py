# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPythonJose(PythonPackage):
    """JOSE implementation in Python"""

    homepage = "https://github.com/mpdavis/python-jose"
    pypi = "python-jose/python-jose-3.3.0.tar.gz"

    license("MIT")

    version("3.5.0", sha256="fb4eaa44dbeb1c26dcc69e4bd7ec54a1cb8dd64d3b4d81ef08d90ff453f2b01b")
    # CVE-2024-33663, CVE-2024-33664
    version(
        "3.3.0",
        sha256="55779b5e6ad599c6336191246e95eb2293a9ddebd555f796a65f838f07e5d78a",
        deprecated=True,
    )

    depends_on("python@3.9:", when="@3.5:", type=("build", "run"))
    depends_on("python@3.6:", type=("build", "run"))
    depends_on("py-setuptools", type="build")

    depends_on("py-rsa@4:", when="@3.4:", type=("build", "run"))
    depends_on("py-rsa@:4", when="@3.4:", type=("build", "run"))
    depends_on("py-rsa", type=("build", "run"))
    depends_on("py-ecdsa@:0.14.1,0.16.0:", type=("build", "run"))
    depends_on("py-pyasn1@0.5:", when="@3.5:", type=("build", "run"))
    depends_on("py-pyasn1", type=("build", "run"))

    def url_for_version(self, version):
        name = "python_jose" if version >= Version("3.5.0") else "python-jose"
        return (
            f"https://files.pythonhosted.org/packages/source/p/python-jose/{name}-{version}.tar.gz"
        )
