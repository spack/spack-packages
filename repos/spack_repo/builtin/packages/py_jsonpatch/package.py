# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyJsonpatch(PythonPackage):
    """Library to apply JSON Patches according to RFC 6902"""

    homepage = "https://github.com/stefankoegl/python-json-patch"
    pypi = "jsonpatch/jsonpatch-1.23.tar.gz"

    maintainers("robertexternbrink")

    license("BSD-3-Clause")

    version("1.48", sha256="81e9a03754137a1201d9b534ddd599cc0eb5983fe941bce238dc8a76e442bb94")
    version("1.33", sha256="9fcd4009c41e6d12348b4a0ff2563ba56a2923a7dfee731d004e212e1ee5030c")
    version("1.23", sha256="49f29cab70e9068db3b1dc6b656cbe2ee4edf7dfe9bf5a0055f17a4b6804a4b9")

    depends_on("py-setuptools", type="build")
    depends_on("py-jsonpointer@1.9:", type=("build", "run"))
    depends_on("python@3.10:", when="@1.34:", type=("build", "run"))
    depends_on("python@3.11:", when="@1.47:", type=("build", "run"))
    depends_on("py-setuptools@77:", when="@1.35:", type="build")
    depends_on("py-jsonpointer@3.2:", when="@1.35:", type=("build", "run"))
    depends_on("py-jsonpointer@3.8:", when="@1.41:", type=("build", "run"))
