# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyConfigobj(PythonPackage):
    """Config file reading, writing and validation."""

    homepage = "https://github.com/DiffSK/configobj"
    pypi = "configobj/configobj-5.0.6.tar.gz"

    maintainers("robertexternbrink")

    version("5.0.9", sha256="03c881bbf23aa07bccf1b837005975993c4ab4427ba57f959afdd9d1a2386848")
    version(
        "5.0.6",
        sha256="a2f5650770e1c87fb335af19a9b7eb73fc05ccf22144eb68db7d00cd2bcb0902",
        deprecated=True,
    )
    version(
        "4.7.2",
        sha256="515ff923462592e8321df8b48c47e3428f8d406ee22b8de77bef969d1af11171",
        deprecated=True,
    )

    # pip silently replaces distutils with setuptools
    depends_on("py-setuptools", type="build")
    depends_on("py-six", when="@:5.0.8", type=("build", "run"))
    depends_on("python@2.7:2.8,3.4:", type=("build", "run"))
    depends_on("python@3.7:", when="@5.0.9:", type=("build", "run"))
