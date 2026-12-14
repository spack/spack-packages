# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyJsonpatch(PythonPackage):
    """Library to apply JSON Patches according to RFC 6902"""

    homepage = "https://github.com/stefankoegl/python-json-patch"
    pypi = "jsonpatch/jsonpatch-1.23.tar.gz"

    license("BSD-3-Clause")

    version("1.49", sha256="6cda5c2a85f8be92056a05122e57aedfe5e7580ff9e0c62624071cd5f45465cb")
    version("1.33", sha256="9fcd4009c41e6d12348b4a0ff2563ba56a2923a7dfee731d004e212e1ee5030c")
    version("1.23", sha256="49f29cab70e9068db3b1dc6b656cbe2ee4edf7dfe9bf5a0055f17a4b6804a4b9")

    depends_on("py-setuptools", type="build")
    depends_on("py-jsonpointer@1.9:", type=("build", "run"))
    depends_on("python@3.11:", when="@1.47:", type=("build", "run"))
    depends_on("py-setuptools@77:", when="@1.35:", type="build")
    depends_on("py-jsonpointer@3.8:", when="@1.41:", type=("build", "run"))
