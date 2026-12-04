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

    with when("@development-2.0"):
        depends_on("cmake@3.12:", type="build")
        # Camellia's own build scripts pin a Trilinos develop snapshot from 2024-12; 16.1.0 is
        # the first release after it.  Intrepid2::PAMatrix (sum-factorized integration) is used
        # when the Trilinos install provides it, which currently means trilinos@develop.
        depends_on(
            "trilinos+mpi+amesos2+belos+ifpack2+intrepid2+kokkos+shards+tpetra+zoltan@16.1.0:"
        )
        # Camellia's HDF5 output uses MPI-IO
        depends_on("hdf5+mpi")
        depends_on("boba", when="+boba")

        conflicts("%gcc@:9", msg="Camellia requires C++20")
        conflicts("%clang@:9", msg="Camellia requires C++20")

    with when("@master"):
        depends_on(
            "trilinos"
            "+amesos+amesos2+belos+epetra+epetraext+exodus+ifpack+ifpack2+intrepid+intrepid2"
            "+kokkos+ml+muelu+sacado+shards+tpetra+zoltan+mumps+superlu-dist+hdf5+mpi"
            "@master,12.12.1:"
        )
        depends_on("moab@:4", when="+moab")

        # Cameilla needs hdf5 but the description "hdf5@:1.8" is
        # determined that "1.8.10" or "1.8.21" does not work.
        # See https://github.com/spack/spack/pull/8337
        depends_on("hdf5@:1.8.21")

    def cmake_args(self):
        spec = self.spec

        if spec.satisfies("@master"):
            options = [
                f"-DTrilinos_PATH:PATH={spec['trilinos'].prefix}",
                f"-DMPI_DIR:PATH={spec['mpi'].prefix}",
                "-DBUILD_FOR_INSTALL:BOOL=ON",
            ]

            if spec.satisfies("+moab"):
                options.extend(
                    ["-DENABLE_MOAB:BOOL=ON", f"-DMOAB_PATH:PATH={spec['moab'].prefix}"]
                )
            else:
                options.append("-DENABLE_MOAB:BOOL=OFF")

            return options

        options = [
            # Camellia includes mpi.h directly, so compile with the MPI wrappers
            self.define("CMAKE_C_COMPILER", spec["mpi"].mpicc),
            self.define("CMAKE_CXX_COMPILER", spec["mpi"].mpicxx),
            self.define("TRILINOS_PATH", spec["trilinos"].prefix),
            self.define("HDF5_ROOT", spec["hdf5"].prefix),
            self.define("CMAKE_POSITION_INDEPENDENT_CODE", True),
            # BUILD_FOR_INSTALL would add the examples to the default build; several of them
            # no longer compile on development-2.0, so build only the library and unit tests
            self.define("BUILD_FOR_INSTALL", False),
            self.define("ENABLE_MOAB", False),
        ]

        if spec.satisfies("+boba"):
            options.append(self.define("BOBA_ROOT", spec["boba"].prefix))

        return options
