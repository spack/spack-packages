# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyEinx(PythonPackage):
    """Einstein notation for tensor operations in Python."""

    homepage = "https://github.com/fferflo/einx"
    pypi = "einx/einx-0.4.3.tar.gz"

    license("MIT")

    version("0.4.3", sha256="be7d81ea1908b9f00e4a467840998fc483c33aa32aaaaa3ada6c8386f693edf9")

    depends_on("py-setuptools@77:", type="build")

    with default_args(type=("build", "run")):
        depends_on("python@3.10:")
        depends_on("py-frozendict")
        depends_on("py-numpy")
        depends_on("py-sympy")
