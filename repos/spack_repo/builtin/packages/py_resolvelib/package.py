# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyResolvelib(PythonPackage):
    """Resolve abstract dependencies into concrete ones."""

    homepage = "https://github.com/sarugaku/resolvelib"
    pypi = "resolvelib/resolvelib-1.0.1.tar.gz"

    maintainers("robertexternbrink")

    license("ISC")

    version("1.2.1", sha256="7d08a2022f6e16ce405d60b68c390f054efcfd0477d4b9bd019cc941c28fad1c")
    version("1.0.1", sha256="04ce76cbd63fded2078ce224785da6ecd42b9564b1390793f64ddecbe997b309")

    depends_on("python@3.9:", type=("build", "run"), when="@1.2:")
    depends_on("py-setuptools@62:", type="build", when="@1.1:")
    depends_on("py-setuptools@36.2.2:", type="build")
    depends_on("py-wheel@0.28:", type="build", when="@:1.1")

    # Setuptools added its own wheel builder in 70.1.
    depends_on("py-wheel", type="build", when="@1.2: ^py-setuptools@:70.0")
