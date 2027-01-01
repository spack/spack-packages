# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyEpochmatch(PythonPackage):
    """Cross-match two astronomical catalogues at a common epoch, using proper motions."""

    homepage = "https://github.com/RakTikoo/epochmatch"
    pypi = "epochmatch/epochmatch-0.1.0.tar.gz"

    license("MIT", checked_by="RakTikoo")
    maintainers("RakTikoo")

    version("0.1.0", sha256="019b0a0e0e95952a8a30d26400ebb0d53f9b91d767051921843cb16df4d819ff")

    depends_on("python@3.10:", type=("build", "run"))
    depends_on("py-setuptools@61:", type="build")
    depends_on("py-astropy@6:", type=("build", "run"))
    depends_on("py-numpy", type=("build", "run"))
    depends_on("py-scipy@1.10:", type=("build", "run"))
