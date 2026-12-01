# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyArgon2Cffi(PythonPackage):
    """The secure Argon2 password hashing algorithm.."""

    homepage = "https://argon2-cffi.readthedocs.io/"
    pypi = "argon2-cffi/argon2-cffi-20.1.0.tar.gz"

    maintainers("robertexternbrink")

    license("MIT")

    version(
        "25.1.0",
        sha256="694ae5cc8a42f4c4e2bf2ca0e64e51e23a040c6a517a85074683d3959e1346c1",
        url="https://files.pythonhosted.org/packages/source/a/argon2-cffi/argon2_cffi-25.1.0.tar.gz",
    )
    version("21.3.0", sha256="d384164d944190a7dd7ef22c6aa3ff197da12962bd04b17f64d4e93d934dba5b")
    version("21.1.0", sha256="f710b61103d1a1f692ca3ecbd1373e28aa5e545ac625ba067ff2feca1b2bb870")
    version("20.1.0", sha256="d8029b2d3e4b4cea770e9e5a0104dd8fa185c1724a0f01528ae4826a6d25f97d")

    depends_on("python@3.6:", when="@21.2:", type=("build", "run"))
    depends_on("python@3.7:", when="@23.1:", type=("build", "run"))
    depends_on("python@3.8:", when="@25.1:", type=("build", "run"))
    depends_on("python@3.5:", when="@21.1:", type=("build", "run"))
    depends_on("python@2.7:2,3.5:", type=("build", "run"))

    depends_on("py-flit-core@3.4:3", when="@21.2:21", type="build")
    with when("@23.1:"):
        depends_on("py-hatchling", type="build")
        depends_on("py-hatch-vcs", type="build")
        depends_on("py-hatch-fancy-pypi-readme", type="build")
    depends_on("py-setuptools", when="@:21.1", type="build")

    depends_on("py-argon2-cffi-bindings", when="@21.2:", type=("build", "run"))
    depends_on("py-typing-extensions", when="@21.2: ^python@:3.7", type=("build", "run"))
    depends_on("py-cffi@1.0.0:", when="@:21.1", type=("build", "run"))
    depends_on("py-six", when="@:20.1", type=("build", "run"))
