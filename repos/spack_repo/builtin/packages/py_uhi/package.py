# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyUhi(PythonPackage):
    """Unified Histogram Interface:
    tools to help library authors work with histograms"""

    homepage = "https://github.com/scikit-hep/uhi"
    pypi = "uhi/uhi-0.3.0.tar.gz"
    git = "https://github.com/scikit-hep/uhi.git"

    maintainers("robertexternbrink")

    license("BSD-3-Clause")

    version("1.2.1", sha256="fc6ee5b2457af544d89804ef5f5530ca5fc948a52e3168cd5c4539b03a742dce")
    version("1.0.0", sha256="331188949b1a49c8db9ef9d50b7c4d4df4606115d147ded97c4f050da8270e74")
    version("0.5.0", sha256="9559bbf2f38f18a2fc1d8f73139396068f88f898d6a9afc833207ec0fd59a31c")
    version("0.4.0", sha256="0dcb6b19775087d38a31ee388cb2c70f2ecfe04c4ffe2ca63223410cae5beefa")
    version("0.3.3", sha256="800caf3a5f1273b08bcc3bb4b49228fe003942e23423812b0110546aad9a24be")
    version("0.3.2", sha256="fd6ed2ae8ce68ba6be37b872de86e7775b45d54f858768c8fdaba162b6452ab2")
    version("0.3.1", sha256="6f1ebcadd1d0628337a30b012184325618047abc01c3539538b1655c69101d91")
    version("0.3.0", sha256="3f441bfa89fae11aa762ae1ef1b1b454362d228e9084477773ffb82d6e9f5d2c")

    depends_on("python@3.9:", type=("build", "run"), when="@1.0:")
    depends_on("python@3.10:", type=("build", "run"), when="@1.1:")
    depends_on("python@3.8:", type=("build", "run"), when="@0.5:")
    depends_on("python@3.7:", type=("build", "run"), when="@0.4:")
    depends_on("python@3.6:", type=("build", "run"))
    depends_on("py-numpy@1.19.3:", type=("build", "run"), when="@1.0:")
    depends_on("py-numpy@1.13.3:", type=("build", "run"))
    depends_on("py-boost-histogram@1.4:", type=("build", "run"), when="@1.0:")
    depends_on("py-boost-histogram@1.6.1:", type=("build", "run"), when="@1.1:")
    depends_on("py-boost-histogram@1:", type=("build", "run"))
    depends_on("py-typing-extensions@3.7:", type=("build", "run"), when="^python@:3.7")
    depends_on("py-typing-extensions@4:", type=("build", "run"), when="@1: ^python@:3.10")
    depends_on("py-hatchling", when="@0.3.2:", type="build")
    depends_on("py-hatch-vcs", when="@0.3.3:", type="build")
    depends_on("py-flit-core@3.2:", when="@0.3.1", type="build")
    depends_on("py-poetry-core@1:", when="@:0.3.0", type="build")
