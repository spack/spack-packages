# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyTrioWebsocket(PythonPackage):
    """A WebSocket client and server for Trio."""

    homepage = "https://github.com/python-trio/trio-websocket"
    pypi = "trio_websocket/trio_websocket-0.12.2.tar.gz"

    license("MIT")

    version("0.12.2", sha256="22c72c436f3d1e264d0910a3951934798dcc5b00ae56fc4ee079d46c7cf20fae")

    depends_on("py-setuptools", type="build")

    with default_args(type=("build", "run")):
        depends_on("python@3.8:")
        depends_on("py-outcome@1.2:")
        depends_on("py-trio@0.11:")
        depends_on("py-wsproto@0.14:")
        depends_on("py-exceptiongroup", when="^python@:3.10")
