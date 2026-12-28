# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyOutcome(PythonPackage):
    """Capture the outcome of Python operations."""

    homepage = "https://github.com/python-trio/outcome"
    pypi = "outcome/outcome-1.3.0.post0.tar.gz"

    license("MIT OR Apache-2.0")

    version(
        "1.3.0.post0", sha256="9dcf02e65f2971b80047b377468e72a268e15c0af3cf1238e6ff14f7f91143b8"
    )

    depends_on("python@3.7:", type=("build", "run"))
    depends_on("py-setuptools", type="build")
    depends_on("py-attrs@19.2:", type=("build", "run"))
