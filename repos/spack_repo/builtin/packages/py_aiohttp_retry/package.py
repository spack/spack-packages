# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyAiohttpRetry(PythonPackage):
    """Retrying HTTP client for aiohttp."""

    homepage = "https://github.com/inyutin/aiohttp_retry"
    pypi = "aiohttp_retry/aiohttp_retry-2.9.1.tar.gz"

    license("MIT")

    version("2.9.1", sha256="8eb75e904ed4ee5c2ec242fefe85bf04240f685391c4879d8f541d6028ff01f1")

    depends_on("python@3.7:", type=("build", "run"))
    depends_on("py-setuptools", type="build")
    depends_on("py-aiohttp", type=("build", "run"))
