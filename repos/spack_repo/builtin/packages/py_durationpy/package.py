# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyDurationpy(PythonPackage):
    """Parse and format Go-style durations in Python."""

    homepage = "https://github.com/icholy/durationpy"
    pypi = "durationpy/durationpy-0.12.tar.gz"

    license("MIT")

    version("0.12", sha256="03e8223034b4a874c1c0022672aead4e6d7ed792bb418be3c5616f6494eb14cc")

    depends_on("python@3.10:", type=("build", "run"))
    depends_on("py-setuptools@77:", type="build")
