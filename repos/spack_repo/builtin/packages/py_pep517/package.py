# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPep517(PythonPackage):
    """Wrappers to build Python packages using PEP 517 hooks."""

    homepage = "https://github.com/pypa/pep517"
    pypi = "pep517/pep517-0.12.0.tar.gz"

    license("MIT")

    version("0.13.1", sha256="1b2fa2ffd3938bb4beffe5d6146cbcb2bda996a5a4da9f31abffd8b24e07b317")
    version("0.12.0", sha256="931378d93d11b298cf511dd634cf5ea4cb249a28ef84160b3247ee9afb4e8ab0")

    depends_on("py-flit-core@2:3", type="build")
    depends_on("py-tomli@1.1:", when="@0.13: ^python@:3.10", type=("build", "run"))
    depends_on("py-tomli@1.1:", when="@:0.12 ^python@3.6:", type=("build", "run"))
    depends_on("py-importlib-metadata", when="^python@:3.7", type=("build", "run"))
    depends_on("py-zipp", when="^python@:3.7", type=("build", "run"))
