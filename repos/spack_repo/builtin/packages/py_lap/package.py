# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyLap(PythonPackage):
    """lap is a linear assignment problem solver using
    Jonker-Volgenant algorithm for dense (LAPJV) or sparse (LAPMOD)
    matrices."""

    homepage = "https://github.com/gatagat/lap"
    pypi = "lap/lap-0.4.0.tar.gz"

    license("BSD-2-Clause")

    version("0.5.14", sha256="06488beb256649a291dc1d8bbd11920c8dc70c3e61057645f68131c479a2a549")
    version("0.4.0", sha256="c4dad9976f0e9f276d8a676a6d03632c3cb7ab7c80142e3b27303d49f0ed0e3b")

    depends_on("cxx", type="build")  # generated
    depends_on("python@3.7:", type=("build", "run"), when="@0.5.12:")
    depends_on("py-setuptools", type="build")
    depends_on("py-setuptools@67.8.0:", type="build", when="@0.5.12:")
    depends_on("py-cython@0.21:", type="build")
    depends_on("py-cython@0.29.32:", type="build", when="@0.5.12:")
    depends_on("py-numpy@1.10.1:", type=("build", "run"))
    depends_on("py-numpy@1.21.6:", type=("build", "run"), when="@0.5.12:")
