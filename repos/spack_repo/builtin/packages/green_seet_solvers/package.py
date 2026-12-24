# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class GreenSeetSolvers(CMakePackage):
    """Exact-diagonalization impurity solver (ed_solver) for the self-energy embedding
    theory (SEET) in the Green's function framework. Uses the EDLib backend and the
    green-mbpt ecosystem, replacing the former ALPSCore/ARPACK-based solvers.
    """

    # Homepage and source
    homepage = "https://www.green-phys.org"
    url = "https://github.com/Green-Phys/green-seet-solvers/archive/refs/tags/v1.0.1.tar.gz"

    # Maintainers and License info
    maintainers("egull", "gauravharsha")
    license("MIT", checked_by="gauravharsha")

    # Versions and checksums
    # NOTE: v1.0.1 pins the green-* dependencies (GREEN_RELEASE) to a fixed
    # release in the upstream CMakeLists, so the build is reproducible with no
    # spack-side patching. v1.0.0 is intentionally not packaged: it fetches
    # green-h5pp / green-params from the floating origin/main branch.
    version("1.0.1", sha256="ed4c09e6461965dcb21d80f27e08fec171734ff735f023358eacf566bbe3e89a")

    # Variant for MPI-parallel exact diagonalization
    variant("mpi", default=True, description="Build ed_solver with MPI support")

    # Build system dependency
    depends_on("cmake@3.27:", type="build")
    depends_on("c", type="build")
    depends_on("cxx", type="build")
    # git is needed at build time: CMake FetchContent clones EDLib and the
    # green-h5pp / green-params dependencies.
    depends_on("git", type="build")

    # Other dependencies
    depends_on("mpi", when="+mpi")
    depends_on("eigen@3.4.0:")
    depends_on("hdf5@1.10.0: ~mpi+hl")
    depends_on("blas")
    depends_on("lapack")

    def cmake_args(self):
        args = [
            self.define_from_variant("USE_MPI", "mpi"),
            self.define("Build_Tests", False),
        ]
        if "+mpi" in self.spec:
            # Tell CMake to use Spack's MPI wrappers
            mpi = self.spec["mpi"]
            args.append(self.define("CMAKE_C_COMPILER", mpi.mpicc))
            args.append(self.define("CMAKE_CXX_COMPILER", mpi.mpicxx))
        return args
