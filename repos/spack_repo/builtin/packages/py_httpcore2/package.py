# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyHttpcore2(PythonPackage):
    """A minimal low-level HTTP client."""

    homepage = "https://github.com/pydantic/httpx2"
    pypi = "httpcore2/httpcore2-2.18.1.tar.gz"

    license("BSD-3-Clause")

    version("2.18.1", sha256="102fedc5041ea203b7776445c5a3a41566d8225b030a4bb33cd9c7486645cd5e")

    variant("asyncio", default=False, description="Enable the asyncio backend")
    variant("http2", default=False, description="Enable HTTP/2 support")
    variant("socks", default=False, description="Enable SOCKS proxy support")
    variant("trio", default=False, description="Enable the Trio backend")

    depends_on("py-hatchling", type="build")
    depends_on("py-hatch-fancy-pypi-readme", type="build")
    depends_on("py-uv-dynamic-versioning@0.14.1:", type="build")

    with default_args(type=("build", "run")):
        depends_on("python@3.11:")
        depends_on("py-h11@0.16:")
        depends_on("py-truststore@0.10:")
        depends_on("py-anyio@4.5:4", when="+asyncio")
        depends_on("py-h2@3:4", when="+http2")
        depends_on("py-socksio@1", when="+socks")
        depends_on("py-trio@0.34:0", when="+trio")
