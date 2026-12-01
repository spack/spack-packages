# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyCaliperReader(PythonPackage):
    """A Python library for reading Caliper .cali files."""

    homepage = "https://github.com/LLNL/Caliper"
    pypi = "caliper-reader/caliper-reader-0.4.0.tar.gz"

    maintainers("robertexternbrink")

    license("BSD-3-Clause")

    version(
        "0.4.1",
        sha256="8864faf06650420374f38060c5a5f1c8c7d48f0617d9029708d7743b78b50d41",
        url="https://files.pythonhosted.org/packages/source/c/caliper-reader/caliper_reader-0.4.1.tar.gz",
    )
    version("0.4.0", sha256="00c2c0165a0665dbae58579a1477cb785b3f11350f060e95a6e5ce42f02d5c37")

    depends_on("py-setuptools", type="build")
