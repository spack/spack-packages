# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Camellia(CMakePackage):
    """Camellia: user-friendly MPI-parallel adaptive finite element package,
    with support for DPG and other hybrid methods, built atop Trilinos.
    """

    homepage = "https://github.com/CamelliaDPG/Camellia"
    git = "https://github.com/CamelliaDPG/Camellia.git"

    maintainers("CamelliaDPG")

    version("development-2.0", branch="development-2.0")
    # The pre-2.0 code base, which is still hosted on Bitbucket
    version("master", branch="master", git="https://bitbucket.org/nateroberts/camellia.git")

    variant(
        "moab",
        default=True,
        when="@master",
        description="Compile with MOAB to include support for reading standard mesh formats",
    )
    variant(
        "boba",
        default=False,
        when="@development-2.0",
        description="Link against the BoBa low-rank tensor library",
    )

    depends_on("c", type="build")
    depends_on("cxx", type="build")

    depends_on("mpi")
    depends_on("trilinos+amesos2+belos+ifpack2+intrepid2+kokkos+mpi+shards+tpetra+zoltan")

    with when("@development-2.0"):
        depends_on("cmake@3.12:", type="build")
        # First release after the Trilinos snapshot that Camellia pins
        depends_on("trilinos@16.1:")
        depends_on("hdf5+mpi")
        depends_on("boba", when="+boba")

        conflicts("%gcc@:9", msg="Camellia requires C++20")
        conflicts("%clang@:9", msg="Camellia requires C++20")

    with when("@master"):
        depends_on(
            "trilinos@12.12.1:"
            "+amesos+epetra+epetraext+exodus+hdf5+ifpack+intrepid+ml+muelu+mumps+sacado"
            "+superlu-dist"
        )
        depends_on("moab@:4", when="+moab")

        # Cameilla needs hdf5 but the description "hdf5@:1.8" is
        # determined that "1.8.10" or "1.8.21" does not work.
        # See https://github.com/spack/spack/pull/8337
        depends_on("hdf5@:1.8.21")

    def cmake_args(self):
        spec = self.spec

        if spec.satisfies("@master"):
            args = [
                self.define("Trilinos_PATH", spec["trilinos"].prefix),
                self.define("MPI_DIR", spec["mpi"].prefix),
                self.define("BUILD_FOR_INSTALL", True),
                self.define_from_variant("ENABLE_MOAB", "moab"),
            ]
            if spec.satisfies("+moab"):
                args.append(self.define("MOAB_PATH", spec["moab"].prefix))
            return args

        args = [
            # Camellia includes mpi.h but does not look for MPI
            self.define("CMAKE_C_COMPILER", spec["mpi"].mpicc),
            self.define("CMAKE_CXX_COMPILER", spec["mpi"].mpicxx),
            self.define("CMAKE_POSITION_INDEPENDENT_CODE", True),
        ]
        if spec.satisfies("+boba"):
            args.append(self.define("BOBA_ROOT", spec["boba"].prefix))
        return args
