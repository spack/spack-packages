# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyTibs(PythonPackage):
    """Python library for creating and manipulating binary data."""

    homepage = "https://github.com/scott-griffiths/tibs"
    pypi = "tibs/tibs-2.0.2.tar.gz"

    license("MIT")

    version("2.0.2", sha256="63a7b87e262c558ccc16be67d34fe60620e39b49bf644ac65e71c4553173ac8f")

    depends_on("python@3.11:", type=("build", "run"))

    with default_args(type="build"):
        depends_on("c")
        depends_on("py-maturin@1.11.5:1")
        depends_on("rust@1.85:")
