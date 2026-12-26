# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyGmxMmpbsa(PythonPackage):
    """gmx_MMPBSA is a tool based on AMBER's MMPBSA.py aiming to perform
    end-state free energy calculations with GROMACS files."""

    homepage = "https://valdes-tresanco-ms.github.io/gmx_MMPBSA/"
    url = "https://github.com/Valdes-Tresanco-MS/gmx_MMPBSA/archive/refs/tags/1.7.1.tar.gz"
    git = "https://github.com/Valdes-Tresanco-MS/gmx_MMPBSA.git"

    maintainers("CISSSCO")

    license("GPL-3.0-only", checked_by="CISSSCO")

    version("1.7.1", sha256="680a4561a8a91f074d3a879e0931d36d17678a6f5b593d3691efc192b7469c50")
    version("1.7.0", sha256="533af8f79c23e9c17e741f43bb974a3742555ba35d447e94a2fbd5c1963cb21c")

    variant("gui", default=False, description="Enable PyQt6 GUI support for gmx_MMPBSA_ana")

    depends_on("python@3.11:3.12", type=("build", "run"))
    depends_on("py-setuptools", type="build")

    with default_args(type=("build", "run")):
        depends_on("py-numpy@1.26.4:1")
        depends_on("py-pandas@2.2.0:2")
        depends_on("py-matplotlib@3.8.0:3")
        depends_on("py-seaborn@0.13.0:0.13")
        depends_on("py-scipy@1.14.1:1")
        depends_on("py-mpi4py@4.0.1:4")
        depends_on("py-parmed@4.2.2:4")
        depends_on("py-tqdm")
        depends_on("py-rich@13:15")

    with default_args(type="run"):
        depends_on("ambertools")
        depends_on("gromacs")
        depends_on("py-pyqt6", when="+gui")

    @property
    def import_modules(self):
        return ["GMXMMPBSA"]
