# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.generic import Package

from spack.package import *


class Xvec(Package):
    """Extensible Vectorization Library (xvec)"""

    homepage = "https://intel.github.io/xvec/"
    git = "https://github.com/intel/xvec.git"

    maintainers("jcortial-safran")

    license("Apache-2.0 WITH LLVM-exception", checked_by="jcortial-safran")

    version("main", branch="main")
    version("2026-12-22", commit="4d3fa540839b1d0d90f8de7a926ee24ce6e9ba4a")

    depends_on("cxx", type="run")

    def install(self, spec, prefix):
        install_tree("include", prefix.include)
