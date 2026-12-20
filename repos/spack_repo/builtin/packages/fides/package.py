# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakeBuilder, CMakePackage
from spack_repo.builtin.build_systems.cuda import CudaPackage

from spack.package import *


class Fides(CMakePackage, CudaPackage):
    """A library that provides a schema for ADIOS2 streams."""

    homepage = "https://gitlab.kitware.com/vtk/fides"
    url = "https://gitlab.kitware.com/vtk/fides/-/archive/v1.0.0/fides-v1.0.0.tar.gz"
    git = "https://gitlab.kitware.com/vtk/fides.git"

    maintainers("caitlinross", "dpugmire")

    version("master", branch="master")
    # Special between-versions release for ParaView 6.2
    version(
        "1.3.0-git.270",
        git="https://gitlab.kitware.com/vtk/fides.git",
        commit="de610808310fb446cfc2beeecfc8194e6d8f1b79",
        get_full_repo=True,
    )
    version(
        "1.3.0",
        sha256="1ba00efd68a1dde418dbc774b19b6c6a02d56c0ee696bdcaeb8c9e54697c6ae0",
        preferred=True,
    )
    version("1.2.0", sha256="12be939d75c765dab9241f9ed2b64af01cce2b10281de402f64fb685e6ccd7df")
    version("1.1.0", sha256="40d2e08b8d5cfdfc809eae6ed2ae0731108ce3b1383485f4934a5ec8aaa9425e")
    version("1.0.0", sha256="c355fdb4ca3790c1fa9a4491a0d294b8f883b6946c540ad9e5633c9fd8c8c3aa")

    variant("mpi", default=True, description="build mpi support")

    depends_on("c", type="build")
    depends_on("cxx", type="build")

    conflicts("+cuda", when="@:1.1")

    # Certain CMake versions have been found to break for our use cases
    depends_on("cmake@3.14.1:3.14,3.18.2:", type="build")
    depends_on("mpi", when="+mpi")
    depends_on("adios2")
    # adios2::Mode::ReadRandomAccess requires adios2 2.8.0.
    # older adios2 supported in https://gitlab.kitware.com/vtk/fides/-/merge_requests/146
    depends_on("adios2@2.8:", when="@1.2")
    depends_on("adios2@2.7:2.8", when="@1.1")

    depends_on("viskores@1:", when="@1.3:")
    depends_on("vtk-m@1.9:", when="@:1.2")
    # vtk-m 2.0 has a breaking change in cmake target name
    depends_on("vtk-m@:1.9", when="@:1.1")

    # Fix missing implicit includes
    @when("%gcc@7:")
    def setup_build_environment(self, env: EnvironmentModifications) -> None:
        env.append_flags("CXXFLAGS", "-include limits -include numeric")

    def cmake_args(self):
        spec = self.spec
        options = [
            self.define("ADIOS2_DIR", spec["adios2"].prefix),
            self.define("FIDES_ENABLE_TESTING", "OFF"),
            self.define("FIDES_ENABLE_EXAMPLES", "OFF"),
        ]

        if spec.satisfies("^vtk-m"):
            options.append(self.define("VTKm_DIR", spec["vtk-m"].prefix))

        options.append(CMakeBuilder.define_cuda_architectures(self))

        return options
