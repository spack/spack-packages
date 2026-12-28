# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Fvtkhdf(CMakePackage):
    """Modern Fortran library for writing VTKHDF format files."""

    maintainers("nncarlson")

    homepage = "https://github.com/nncarlson/fvtkhdf"
    url = "https://github.com/nncarlson/fvtkhdf/releases/download/v0.8.0/fvtkhdf-0.8.0.tar.gz"
    git = "https://github.com/nncarlson/fvtkhdf.git"

    license("BSD-2-Clause")

    conflicts(
        "platform=windows", msg="This package is not supported on native Windows; use WSL instead."
    )

    version("0.8.0", sha256="b4b1e853a3b798bf0d520393b4c26b1e9dc474e36cb696f061225e29746734e5")
    version("0.7.0", sha256="bf32b5b5314eca7074d9fac0a128d56ca360b9dd66fac49081eae982e437239e")
    version("0.6.1", sha256="72d44c0b715d84d73b73310f8f654bb10495a820b07915e43ca9aa490bfa06d8")
    version("0.6.0", sha256="3b3eb63cd4cfd29fbadb39f8518a751e64f385ac7c8e4bf3da0407e62728db2e")
    version("0.5.1", sha256="e7bf499335a2f29a44b34b0c833fb19574a934702eaa6bc6b38e82fc443bf50a")

    variant("shared", default=True, description="Build shared libraries")
    variant("mpi_f08", default=True, description="Expose mpi_f08 communicator overloads")

    depends_on("c", type="build")
    depends_on("fortran", type="build")
    depends_on("cmake@3.28:", type="build")
    depends_on("mpi")
    depends_on("hdf5@1.14:1.14+mpi")
    depends_on("python@3:", type="build")
    depends_on("py-fypp", type="build")

    def cmake_args(self):
        return [
            self.define("ENABLE_MPI", True),
            self.define_from_variant("USE_MPI_F08", "mpi_f08"),
            self.define_from_variant("BUILD_SHARED_LIBS", "shared"),
            self.define("BUILD_HTML", False),
            self.define("BUILD_EXAMPLES", False),
            self.define("BUILD_TESTING", False),
        ]
