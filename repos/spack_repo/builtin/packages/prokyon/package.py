# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Prokyon(CMakePackage):
    """Prokyon is a library for on-the-fly machine learning of interatomic
    potentials. It runs inside an atomistic simulation program like CP2K and
    replaces most of the expensive reference calculations by predictions once
    the trained model is reliable."""

    homepage = "https://prokyon-lib.org"
    git = "https://github.com/brehm-group/prokyon.git"
    url = "https://github.com/brehm-group/prokyon/archive/refs/tags/v0.1.1.tar.gz"

    maintainers("mkrack", "omidshy")

    license("MIT", checked_by="mkrack")

    version("main", branch="main")
    version("0.1.3", sha256="246bd1f366eca89a2caadf4cbfa44385cc0317ea9a064893cf344c336bfdf0e2")

    variant("openmp", default=True, description="Build the OpenMP instead of the serial library")
    variant("shared", default=True, description="Build a shared library (otherwise static)")

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    # For the Fortran module
    depends_on("fortran", type="build")
    depends_on("cmake@3.18:", type="build")

    # CMake requires OpenMP even for the serial library
    conflicts("%apple-clang", msg="Prokyon requires a compiler with OpenMP support")

    # The serial library always uses the BLAS/LAPACK code of the bundled Eigen
    with when("+openmp"):
        depends_on("blas")
        depends_on("lapack")
        # Without LAPACKE, Prokyon silently falls back to the code of the bundled Eigen
        depends_on("netlib-lapack+lapacke", when="^[virtuals=lapack] netlib-lapack")

    def cmake_args(self):
        spec = self.spec
        args = [
            self.define_from_variant("BUILD_OMP", "openmp"),
            self.define("BUILD_SERIAL", spec.satisfies("~openmp")),
            self.define_from_variant("BUILD_SHARED_LIB", "shared"),
            self.define("BUILD_STATIC_LIB", spec.satisfies("~shared")),
            self.define("BUILD_EXECUTABLES", False),
            self.define("BUILD_FORTRAN", True),
            self.define("BUILD_TESTS", self.run_tests),
            # The compiler wrappers of Spack add the flags for the selected target
            self.define("USE_MARCH_NATIVE", False),
            # Use only the BLAS/LAPACK provided by Spack
            self.define("CMAKE_DISABLE_FIND_PACKAGE_OpenBLAS", True),
        ]
        if spec.satisfies("+openmp"):
            args += [
                self.define("BLAS_LIBRARIES", spec["blas"].libs.joined(";")),
                self.define("LAPACK_LIBRARIES", spec["lapack"].libs.joined(";")),
            ]
        return args

    @property
    def libs(self):
        name = "libprokyon_omp" if self.spec.satisfies("+openmp") else "libprokyon"
        return find_libraries(
            name, root=self.prefix, shared=self.spec.satisfies("+shared"), recursive=True
        )
