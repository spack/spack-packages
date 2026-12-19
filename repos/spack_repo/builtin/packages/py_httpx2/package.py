# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyHttpx2(PythonPackage):
    """An HTTP client with sync and async APIs."""

    homepage = "https://github.com/pydantic/httpx2"
    pypi = "httpx2/httpx2-2.18.1.tar.gz"

    license("BSD-3-Clause")

    version("2.18.1", sha256="f88c9d269efd0b6ee4a8e646a58d2729e91deca8573c99b735de5c9623cb58d6")

    variant("http2", default=False, description="Enable HTTP/2 support")

    depends_on("py-hatchling", type="build")
    depends_on("py-hatch-fancy-pypi-readme", type="build")
    depends_on("py-uv-dynamic-versioning@0.14.1:", type="build")

    with default_args(type=("build", "run")):
        depends_on("python@3.11:")
        depends_on("py-truststore@0.10:")
        depends_on("py-httpcore2@=2.18.1+asyncio", when="@=2.18.1")
        depends_on("py-anyio@4.10:")
        depends_on("py-idna@3.18:")
        depends_on("py-typing-extensions@4.5:", when="^python@:3.12")
        depends_on("py-httpcore2+http2", when="+http2")
        depends_on("py-h2@3:4", when="+http2")

    def setup_build_environment(self, env):
        env.set("UV_DYNAMIC_VERSIONING_BYPASS", f"v{self.version}")
