# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)
from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyParseType(PythonPackage):
    """parse_type extends the parse module (opposite of string.format())."""

    homepage = "https://github.com/jenisys/parse_type"
    pypi = "parse-type/parse_type-0.6.0.tar.gz"

    license("MIT")

    version("0.6.6", sha256="513a3784104839770d690e04339a8b4d33439fcd5dd99f2e4580f9fc1097bfb2")
    version("0.6.0", sha256="20b43c660e48ed47f433bce5873a2a3d4b9b6a7ba47bd7f7d2a7cec4bec5551f")

    depends_on("py-setuptools@77:", type="build", when="@0.6.5:")
    depends_on("py-setuptools", type="build")
    depends_on("py-setuptools-scm", type="build", when="@0.6.4:")
    depends_on("py-parse@1.18.0:", type=("build", "run"))
    depends_on("py-six@1.15:", type=("build", "run"), when="@0.6.1:")
    depends_on("py-six@1.11:", type=("build", "run"))
