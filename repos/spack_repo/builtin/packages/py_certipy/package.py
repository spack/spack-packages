# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyCertipy(PythonPackage):
    """A simple python tool for creating certificate authorities
    and certificates on the fly."""

    pypi = "certipy/certipy-0.1.3.tar.gz"

    maintainers("robertexternbrink")

    version("0.2.3", sha256="4e8701e6a2f281e7a154c2f368cff4edf374009084d29788cbe8c3838897784f")
    version("0.1.3", sha256="695704b7716b033375c9a1324d0d30f27110a28895c40151a90ec07ff1032859")

    depends_on("py-setuptools", type="build")
    depends_on("py-pyopenssl", when="@:0.1", type=("build", "run"))
    with when("@0.2:"):
        depends_on("python@3.7:", type=("build", "run"))
        depends_on("py-setuptools@64:", type="build")
        depends_on("py-setuptools-scm@7:", type="build")
        depends_on("py-cryptography", type=("build", "run"))
