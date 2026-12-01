# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyEcdsa(PythonPackage):
    """ECDSA cryptographic signature library (pure python)"""

    homepage = "https://github.com/warner/python-ecdsa"
    pypi = "ecdsa/ecdsa-0.15.tar.gz"

    maintainers("robertexternbrink")

    license("MIT")

    version("0.19.2", sha256="62635b0ac1ca2e027f82122b5b81cb706edc38cd91c63dda28e4f3455a2bf930")
    version(
        "0.15",
        sha256="8f12ac317f8a1318efa75757ef0a651abe12e51fc1af8838fb91079445227277",
        deprecated=True,
    )
    version(
        "0.13.2",
        sha256="5c034ffa23413ac923541ceb3ac14ec15a0d2530690413bff58c12b80e56d884",
        deprecated=True,
    )

    depends_on("python@2.6:2.8,3.5:", when="@0.19:", type=("build", "run"))
    depends_on("python@2.6:2.8,3.6:", when="@0.19.1:", type=("build", "run"))
    depends_on("python@2.6:2.8,3.3:", type=("build", "run"))
    depends_on("py-setuptools", type="build")
    depends_on("py-six@1.9.0:", type=("build", "run"))
