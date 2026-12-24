# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.makefile import MakefilePackage

from spack.package import *


class GoblinHmcSim(MakefilePackage):
    """
    The Goblin HMC-Sim is a Hybrid Memory Cube
    Functional Simulation Environment
    """

    homepage = "https://github.com/tactcomplabs/gc64-hmcsim"
    git = "https://github.com/tactcomplabs/gc64-hmcsim"
    # The version numbers track the SST they were released with
    url = "https://github.com/tactcomplabs/gc64-hmcsim/archive/refs/tags/sst-8.0.0-release.tar.gz"

    maintainers("berquist")

    license("BSD-2-Clause")

    version("8.0.0", sha256="8a5e6b701865a581f15965d3ddd8c7d301b15f4b63543c444058e9c3688fd2c8")

    version("main", branch="main")

    variant("shared", default=True, description="Build the shared library")
    variant("static", default=True, description="Build the static library")

    conflicts("~shared~static", msg="At least one of +shared or +static must be enabled")

    depends_on("c", type="build")

    def build(self, spec, prefix):
        """Build each requested library with its own call to make."""
        # "make -j all" runs both shared and static targets
        # simultaneously, each of which run "make -C ./cmc/", and the
        # in-tree build leads to a race between the cmc object files.
        if spec.satisfies("+shared"):
            make(f"libhmcsim.{dso_suffix}")
        if spec.satisfies("+static"):
            make("libhmcsim.a")

    def install(self, spec, prefix):
        install_tree(".", prefix)
