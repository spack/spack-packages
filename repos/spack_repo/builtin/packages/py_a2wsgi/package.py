# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyA2wsgi(PythonPackage):
    """Convert WSGI app to ASGI app or ASGI app to WSGI app."""

    homepage = "https://github.com/abersheeran/a2wsgi"
    pypi = "a2wsgi/a2wsgi-1.6.0.tar.gz"

    license("Apache-2.0")

    version("1.10.11", sha256="a0e9a63d8120138cdaf63548a6cb4ea477d82bd8037a37ebf7f69448f5946653")
    version("1.7.0", sha256="a906f62c0250eb0201120b93417dd0b12b105b5db35af431bfe86ef0dc5bbab2")
    version("1.6.0", sha256="67a9902db6da72c268a24d4e5d01348f736980a577279b7df801c8902aba8554")

    depends_on("python@3.8:", when="@1.8:", type=("build", "run"))
    depends_on("python@3.6.2:", type=("build", "run"))

    depends_on("py-typing-extensions", when="@1.10.5: ^python@:3.10", type=("build", "run"))
    depends_on("py-pdm-backend", when="@1.8:", type="build")
    depends_on("py-pdm-pep517@1.0.0:", when="@:1.7", type=("build", "run"))
