# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyAcmeTiny(PythonPackage):
    """A tiny script to issue and renew TLS certs from Let's Encrypt."""

    homepage = "https://github.com/diafygi/acme-tiny"
    git = "https://github.com/diafygi/acme-tiny.git"

    license("MIT")

    version("master", branch="master")
    version("5.0.3", tag="5.0.3", commit="dc2c102314a56580facafce2249b292cebcfc42b")
    version("4.0.4", commit="5350420d35177eda733d85096433a24e55f8d00e")

    depends_on("python@3.7:", when="@5.0.2:", type=("build", "run"))
    depends_on("py-setuptools@77:", when="@5.0.2:", type="build")
    depends_on("py-setuptools", type=("build", "run"))
    depends_on("py-setuptools-scm", when="@:5.0.1", type="build")
