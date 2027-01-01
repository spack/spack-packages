# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyTorchEma(PythonPackage):
    """A small library for maintaining exponential moving averages of PyTorch model
    parameters."""

    homepage = "https://github.com/fadel/pytorch_ema"
    pypi = "torch-ema/torch_ema-0.3.tar.gz"
    git = "https://github.com/fadel/pytorch_ema.git"

    maintainers("CISSSCO")

    license("MIT", checked_by="CISSSCO")

    version("0.3", sha256="5a3595405fa311995f01291a1d4a9242d6be08a0fc9db29152ec6cfd586ea414")

    depends_on("py-setuptools", type="build")
    depends_on("py-torch", type=("build", "run"))

    @property
    def import_modules(self):
        return ["torch_ema"]
