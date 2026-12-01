# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyHttptools(PythonPackage):
    """httptools is a Python binding for the nodejs HTTP parser."""

    homepage = "https://github.com/MagicStack/httptools"
    pypi = "httptools/httptools-0.1.1.tar.gz"

    maintainers("robertexternbrink")

    license("MIT")

    version("0.9.0", sha256="d484ebb7e3a3f3597b0f645fbd1b85633674ca808c1f5ba11c2caf7c66f5c8b6")
    version("0.6.4", sha256="4e93eee4add6493b59a5c514da98c939b244fce4a0d8879cd3f466562f4b7d5c")
    version("0.5.0", sha256="295874861c173f9101960bba332429bb77ed4dcd8cdf5cee9922eb00e4f6bc09")
    version("0.1.1", sha256="41b573cf33f64a8f8f3400d0a7faf48e1888582b6f6e02b82b9bd4f0bf7497ce")

    depends_on("c", type="build")  # generated

    depends_on("python@3.8:", when="@0.6.4:", type=("build", "run"))
    depends_on("python@3.9:", when="@0.7:", type=("build", "run"))
    depends_on("python@3.5:", type=("build", "run"))
    depends_on("py-setuptools", type="build")
    depends_on("py-setuptools@=80.9.0", when="@0.7", type="build")
    depends_on("py-setuptools@80.9.0:82.0.1", when="@0.8:", type="build")
    depends_on("py-cython@0.29.24:", when="@0.6.2:", type="build")
    depends_on("py-cython@3.1:", when="@0.7:", type="build")
    depends_on("py-cython@0.29.24:0.29", when="@0.5.0", type="build")
    depends_on("py-cython@0.29.14:", when="@0.1.1", type="build")
