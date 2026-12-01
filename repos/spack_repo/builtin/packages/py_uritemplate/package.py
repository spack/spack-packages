# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyUritemplate(PythonPackage):
    """Simple python library to deal with URI Templates."""

    homepage = "https://uritemplate.readthedocs.org/"
    pypi = "uritemplate/uritemplate-3.0.0.tar.gz"

    maintainers("robertexternbrink")

    license("Apache-2.0")

    version("4.2.0", sha256="480c2ed180878955863323eea31b0ede668795de182617fef9c6ca09e6ec9d0e")
    version("4.1.1", sha256="4346edfc5c3b79f694bccd6d6099a322bbeb628dbf2cd86eea55a456ce5124f0")
    version("3.0.0", sha256="c02643cebe23fc8adb5e6becffe201185bf06c40bda5c0b4028a93f1527d011d")

    depends_on("python@3.9:", when="@4.2:", type=("build", "run"))
    depends_on("py-setuptools", type="build")
