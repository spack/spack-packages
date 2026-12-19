# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyGraphemeu(PythonPackage):
    """Unicode grapheme cluster helpers for working with user-perceived characters."""

    homepage = "https://github.com/timendum/grapheme"
    pypi = "graphemeu/graphemeu-0.7.2.tar.gz"

    license("MIT")

    version("0.11.0", sha256="d03e0f625dcf8c6ff81e52d85bacad3f1ecf66c54df27a2dbd0544a0d02903d4")
    version("0.7.2", sha256="42bbe373d7c146160f286cd5f76b1a8ad29172d7333ce10705c5cc282462a4f8")

    depends_on("python@3.7:", type=("build", "run"))
    depends_on("python@3.10:", when="@0.9:", type=("build", "run"))
    depends_on("py-hatchling", type="build")
