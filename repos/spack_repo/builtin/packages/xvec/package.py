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

    depends_on("cxx", type="run")

    def install(self, spec, prefix):
        install_tree("include", prefix.include)
