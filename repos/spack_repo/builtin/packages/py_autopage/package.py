# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyAutopage(PythonPackage):
    """Automatically page command-line output."""

    homepage = "https://github.com/zaneb/autopage"
    pypi = "autopage/autopage-0.6.0.tar.gz"

    license("Apache-2.0")

    version("0.6.0", sha256="42d07de90de63e83762828028bfd56d19906a18f7c951ef6eef3e9ad48a3071d")

    depends_on("python@3.6:", type=("build", "run"))
    depends_on("py-setuptools@43:", type="build")
    depends_on("py-wheel", type="build")
