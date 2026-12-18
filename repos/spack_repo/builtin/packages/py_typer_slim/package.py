# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyTyperSlim(PythonPackage):
    """Compatibility distribution for projects that depend on Typer Slim."""

    homepage = "https://typer.tiangolo.com"
    pypi = "typer_slim/typer_slim-0.24.0.tar.gz"

    license("MIT")

    version("0.24.0", sha256="f0ed36127183f52ae6ced2ecb2521789995992c521a46083bfcdbb652d22ad34")

    depends_on("python@3.10:", type=("build", "run"))
    depends_on("py-pdm-backend", type="build")
    depends_on("py-typer@0.24:", type="run")
