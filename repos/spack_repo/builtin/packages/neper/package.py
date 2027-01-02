# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Neper(CMakePackage):
    """Neper is a software package for polycrystal generation and meshing.
    The polycrystals can be 2D or 3D."""

    homepage = "https://neper.info/"
    url = "https://github.com/neperfepx/neper/archive/refs/tags/v4.10.1.tar.gz"

    maintainers("jcortial-safran")

    license("GPL-3.0-only", checked_by="jcortial-safran")

    version("8.0.0", sha256="d0f6e5168d33ac57fd3fc678a1a7b0a049058408f6d137fe1cfba2e5b5a152ff")
    version("7.0.1", sha256="af52494ea343df596f99303a8ebf1f2aef8acf63c00b2c7c90afccdcb7e80807")
    version("5.0.0", sha256="b6bc63db2f1090b0a78117d43bc3be823960b46f04b4b8978a81b7dd1c06dccc")
    version("4.10.1", sha256="73aeb29658a73fa5fd1deec74daacc1d43fcf0f771da4157a00fb3736dbdc37e")

    variant(
        "gsl",
        default=True,
        description="Deprecated: Compilation fails when GSL is disabled",
        when="@:5",
    )
    conflicts("~gsl", msg="Compilation fails when GSL is disabled")

    variant("openmp", default=True, description="Enable OpenMP")
    variant(
        "hdf5",
        default=True,
        description="Enable HDF5 simulation file support",
        when="@8:",
    )
    variant(
        "nlopt",
        default="external",
        description="Enable NlOpt, using either the vendored or an external package",
        values=("none", "internal", "external"),
        multi=False,
        when="@:5",
    )
    variant(
        "scotch",
        default="external",
        description="Enable SCOTCH, using either the vendored or an external package",
        values=("none", "internal", "external"),
        multi=False,
    )

    depends_on("c", type="build")
    depends_on("cxx", type="build")

    depends_on("gmsh@4.9:", when="@7:")
    depends_on("gsl")
    depends_on("hdf5~mpi", when="+hdf5")
    depends_on(
        "gsl+external-cblas", when="@7:"
    )  # Linking fails when GSL is built with internal CBLAS
    depends_on("nlopt", when="nlopt=external")
    depends_on("scotch", when="scotch=external")

    depends_on("cmake@3:", type="build")

    root_cmakelists_dir = "src"

    def cmake_args(self):
        args = [
            self.define("CMAKE_INSTALL_COMPLETION", True),
            self.define("CMAKE_INSTALL_COMPLETION_PREFIX", self.prefix),
            self.define_from_variant("HAVE_OPENMP", "openmp"),
            self.define("HAVE_LIBSCOTCH", not self.spec.satisfies("scotch=none")),
            self.define("FORCE_BUILTIN_LIBSCOTCH", self.spec.satisfies("scotch=internal")),
        ]
        if self.spec.satisfies("@:5"):
            args += [
                self.define("HAVE_NLOPT", not self.spec.satisfies("nlopt=none")),
                self.define("FORCE_BUILTIN_NLOPT", self.spec.satisfies("nlopt=internal")),
            ]
        if self.spec.satisfies("@8:"):
            args.append(self.define_from_variant("HAVE_HDF5", "hdf5"))

        return args
