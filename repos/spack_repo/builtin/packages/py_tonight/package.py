# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyTonight(PythonPackage):
    """Rank a list of sky targets into an observing plan for one night at one site."""

    homepage = "https://github.com/RakTikoo/tonight"
    pypi = "tonight/tonight-0.1.1.tar.gz"

    license("MIT", checked_by="RakTikoo")
    maintainers("RakTikoo")

    version("0.1.1", sha256="38603ad05694ecdfb0fe4b8971b2a00b4381fa8f46626933b469e904698bee7e")

    depends_on("python@3.10:", type=("build", "run"))
    depends_on("py-setuptools@61:", type="build")
    depends_on("py-astropy@6:", type=("build", "run"))
    depends_on("py-astroplan@0.10:", type=("build", "run"))
    depends_on("py-numpy", type=("build", "run"))
