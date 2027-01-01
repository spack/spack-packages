# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyBjd(PythonPackage):
    """Batch-convert observation times in a CSV or FITS table to BJD_TDB."""

    homepage = "https://github.com/RakTikoo/bjd"
    pypi = "bjd/bjd-0.1.0.tar.gz"

    license("MIT", checked_by="RakTikoo")
    maintainers("RakTikoo")

    version("0.1.0", sha256="9bbdc44f3cc11cc1b599379ad35f00478e6f4291c59c1f124ca996bd0378c0cb")

    depends_on("python@3.10:", type=("build", "run"))
    depends_on("py-setuptools@61:", type="build")
    depends_on("py-astropy@6:", type=("build", "run"))
    depends_on("py-numpy@1.24:", type=("build", "run"))
