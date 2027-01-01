# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyFitspeek(PythonPackage):
    """Turn FITS image files into contact-sheet PNGs with header stamps."""

    homepage = "https://github.com/RakTikoo/fitspeek"
    pypi = "fitspeek/fitspeek-0.1.0.tar.gz"

    license("MIT", checked_by="RakTikoo")
    maintainers("RakTikoo")

    version("0.1.0", sha256="b6ba2c6a7a7c46aeb50c15c942118e09980871009742db00fd4a839ee6c50ca4")

    depends_on("python@3.10:", type=("build", "run"))
    depends_on("py-setuptools@61:", type="build")
    depends_on("py-astropy@5:", type=("build", "run"))
    depends_on("py-numpy", type=("build", "run"))
    depends_on("py-matplotlib", type=("build", "run"))
