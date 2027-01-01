# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyFitslog(PythonPackage):
    """Turn a folder tree of telescope FITS files into one clean night-log CSV."""

    homepage = "https://github.com/RakTikoo/fitslog"
    pypi = "fitslog/fitslog-0.3.0.tar.gz"

    license("MIT", checked_by="RakTikoo")
    maintainers("RakTikoo")

    version("0.3.0", sha256="c429629d4bea8db2c1d83274935bee0e61c8a667b539ed6d77ffe1a6710ac88d")

    depends_on("python@3.10:", type=("build", "run"))
    depends_on("py-setuptools@61:", type="build")
    depends_on("py-astropy@5.1:", type=("build", "run"))
