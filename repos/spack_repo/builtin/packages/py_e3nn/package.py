# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyE3nn(PythonPackage):
    """Equivariant convolutional neural networks for the group E(3) of 3 dimensional
    rotations, translations, and mirrors."""

    homepage = "https://e3nn.org/"
    pypi = "e3nn/e3nn-0.6.0.tar.gz"
    git = "https://github.com/e3nn/e3nn.git"

    maintainers("CISSSCO")

    license("MIT", checked_by="CISSSCO")

    version("0.6.0", sha256="5c2b414e9527aad27d755ae9546596e3f7706f45a21dae71c7deedb6c048e4de")
    version("0.5.9", sha256="1902e1f283d723748ce9e86b91573da4436ac110f40784851df890f75da86663")
    version("0.4.4", sha256="51c91a84c1fb72e7e3600000958fa8caad48f8270937090fb8d0f8bfffbb3525")

    depends_on("python@3.8:", when="@0.6:", type=("build", "run"))
    depends_on("python@3.7:", when="@:0.5", type=("build", "run"))

    depends_on("py-setuptools", type="build")
    depends_on("py-setuptools-scm", when="@0.5:", type="build")

    with default_args(type=("build", "run")):
        depends_on("py-sympy")
        depends_on("py-scipy")
        depends_on("py-opt-einsum-fx@0.1.4:")
        depends_on("py-torch@2.2.0:", when="@0.6:")
        depends_on("py-torch@1.8.0:", when="@:0.5")

    @property
    def import_modules(self):
        return ["e3nn"]
