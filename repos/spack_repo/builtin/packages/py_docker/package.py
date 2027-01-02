# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyDocker(PythonPackage):
    """A Python library for the Docker Engine API."""

    homepage = "https://github.com/docker/docker-py"
    pypi = "docker/docker-4.2.1.tar.gz"

    license("Apache-2.0")

    version("7.2.0", sha256="cebb93773d334f778e023a7ee352a8d6e13ab1bd3b863a4d4a59dec897df43ac")
    version("6.1.0", sha256="cb697eccfeff55d232f7a7f4f88cd3770d27327c38d6c266b8f55c9f14a8491e")
    version("6.0.1", sha256="896c4282e5c7af5c45e8b683b0b0c33932974fe6e50fc6906a0a83616ab3da97")
    version("5.0.3", sha256="d916a26b62970e7c2f554110ed6af04c7ccff8e9f81ad17d0d40c75637e227fb")
    version("4.2.1", sha256="380a20d38fbfaa872e96ee4d0d23ad9beb0f9ed57ff1c30653cbeb0c9c0964f2")

    variant("ssh", default=False, description="Required to use docker-py over SSH")

    depends_on("python@3.8:", when="@7:", type=("build", "run"))
    depends_on("py-hatchling", when="@7.1:", type="build")
    depends_on("py-hatch-vcs", when="@7.1:", type="build")
    depends_on("py-setuptools", when="@:7.0", type="build")
    depends_on("py-setuptools@45:", when="@6:7.0", type="build")
    depends_on("py-setuptools-scm+toml@6.2:", when="@6:7.0", type="build")
    depends_on("py-six@1.4.0:", when="@4.2.1", type=("build", "run"))
    depends_on("py-websocket-client@0.32.0:", when="@:6", type=("build", "run"))
    depends_on("py-requests@2.14.2:2.17,2.18.1:", type=("build", "run"))
    depends_on("py-requests@2.26.0:", when="@6:", type=("build", "run"))
    depends_on("py-packaging@14.0:", when="@6:7.0", type=("build", "run"))
    depends_on("py-urllib3@1.26.0:", when="@6:", type=("build", "run"))

    depends_on("py-paramiko@2.4.3:", when="@6:+ssh", type=("build", "run"))
    depends_on("py-paramiko@2.4.2:", when="+ssh", type=("build", "run"))
