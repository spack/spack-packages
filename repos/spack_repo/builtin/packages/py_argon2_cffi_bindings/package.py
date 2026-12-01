# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyArgon2CffiBindings(PythonPackage):
    """Low-level CFFI bindings for Argon2."""

    homepage = "https://github.com/hynek/argon2-cffi-bindings"
    pypi = "argon2-cffi-bindings/argon2-cffi-bindings-21.2.0.tar.gz"

    maintainers("robertexternbrink")

    license("MIT")

    version(
        "26.2.0",
        sha256="f21ab89bb9850f32b9ca038d9961424bb0d3669d579cbbbfed068cffa6fc0643",
        url="https://files.pythonhosted.org/packages/source/a/argon2-cffi-bindings/argon2_cffi_bindings-26.2.0.tar.gz",
    )
    version("21.2.0", sha256="bb89ceffa6c791807d1305ceb77dbfacc5aa499891d2c55661c6459651fc39e3")

    depends_on("c", type="build")  # generated

    depends_on("python@3.6:", type=("build", "run"))
    depends_on("python@3.10:", when="@26.2:", type=("build", "run"))
    depends_on("py-setuptools@45:", when="@:25", type="build")
    with when("@26.2:"):
        depends_on("py-scikit-build-core@1:", type="build")
        depends_on("py-setuptools-scm@8:", type="build")
        depends_on("cmake@3.20:", type="build")
        depends_on("ninja", type="build")
        depends_on("py-cffi@2:", when="^python@3.14", type=("build", "run"))
        depends_on("py-cffi@2.1.1:", when="^python@3.15:", type=("build", "run"))
    depends_on("py-setuptools-scm@6.2:", type="build")
    depends_on("py-cffi@1.0.1:", type=("build", "run"))
