# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPystache(PythonPackage):
    """Pystache is a Python implementation of Mustache. Mustache is a
    framework-agnostic, logic-free templating system inspired by ctemplate and
    et."""

    homepage = "https://github.com/sarnold/pystache"
    git = "https://github.com/sarnold/pystache"
    pypi = "pystache/pystache-0.6.0.tar.gz"

    maintainers("robertexternbrink")

    license("MIT")

    version("0.6.8", sha256="3707518e6a4d26dd189b07c10c669b1fc17df72684617c327bd3550e7075c72c")
    version("0.6.0", sha256="93bf92b2149a4c4b58d12142e2c4c6dd5c08d89e4c95afccd4b6efe2ee1d470d")

    depends_on("python@3.8:", when="@0.6.5:", type=("build", "run"))
    depends_on("py-setuptools@40.8:", type="build")
    depends_on("py-setuptools@42:", when="@0.6.4:", type="build")
    depends_on("py-versioningit@1.1.1:", when="@0.6.4", type="build")
    depends_on("py-setuptools@61:", when="@0.6.5:", type="build")
    depends_on("py-setuptools-scm@6.2:+toml", when="@0.6.5:", type="build")
    depends_on("py-importlib-metadata@4.6:", when="@0.6.5: ^python@:3.9", type=("build", "run"))
