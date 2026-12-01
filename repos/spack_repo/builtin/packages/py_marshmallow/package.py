# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyMarshmallow(PythonPackage):
    """marshmallow is an ORM/ODM/framework-agnostic library for converting
    complex datatypes, such as objects, to and from native Python datatypes."""

    homepage = "https://github.com/marshmallow-code/marshmallow"
    pypi = "marshmallow/marshmallow-3.15.0.tar.gz"

    maintainers("haralmha")

    license("MIT")

    version("4.4.0", sha256="9e6ffa8511012ca89732324c1c253efd7b4d35632dcbdf80aa793fe01804af3e")
    version("3.26.2", sha256="bbe2adb5a03e6e3571b573f42527c6fe926e17467833660bebd11593ab8dfd57")
    version(
        "3.19.0",
        sha256="90032c0fd650ce94b6ec6dc8dfeb0e3ff50c144586462c389b81a07205bedb78",
        deprecated=True,
    )
    version(
        "3.15.0",
        sha256="2aaaab4f01ef4f5a011a21319af9fce17ab13bf28a026d1252adab0e035648d5",
        deprecated=True,
    )

    depends_on("python@3.7:", type=("build", "run"))
    depends_on("python@3.8:", when="@3.21:", type=("build", "run"))
    depends_on("python@3.9:", when="@3.23:", type=("build", "run"))
    depends_on("python@3.11:", when="@4.4:", type=("build", "run"))
    depends_on("py-setuptools", when="@:3.20", type="build")
    depends_on("py-flit-core@:3", when="@3.21:4.3", type="build")
    depends_on("py-flit-core@4", when="@4.4:", type="build")
    depends_on("py-packaging", when="@:3", type=("build", "run"))
    depends_on("py-packaging@17:", when="@3.19.0:3", type=("build", "run"))
