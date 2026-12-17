# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

import os
import shutil

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Cwipi(CMakePackage):
    """CWIPI (Coupling With Interpolation Parallel Interface) is a parallel
    coupling library developed at ONERA for code coupling, with C, Fortran
    and Python interfaces. It embeds the ParaDiGM library."""

    homepage = "https://github.com/onera/cwipi"
    url = "https://github.com/onera/cwipi/archive/refs/tags/cwipi-1.4.0.tar.gz"

    maintainers("messahelramzi")

    license("LGPL-3.0-or-later")

    version("1.4.0", sha256="ddce0c546f85d4562697bc05bf038d0942bffc0e5e675e517da157714c4f7a0c")

    variant("fortran", default=False, description="Build the Fortran interface")
    variant("python", default=False, description="Build the Python bindings")
    variant("shared", default=True, description="Build shared libraries")

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("fortran", type="build", when="+fortran")

    depends_on("cmake@3.16:", type="build")
    depends_on("mpi")

    with when("+python"):
        depends_on("python@3.8:", type=("build", "link", "run"))
        depends_on("py-numpy", type=("build", "link", "run"))
        depends_on("py-mpi4py", type=("build", "link", "run"))
        depends_on("py-cython", type="build")

    # The release tarball does not contain the ParaDiGM git submodule
    # (external/paradigm); fetch the exact revision pinned by cwipi 1.4.0.
    # It is staged next to the sources and copied into place before configure,
    # because Spack skips resource placement onto an already existing
    # (here empty) external/paradigm directory.
    resource(
        name="paradigm",
        url="https://github.com/onera/paradigm/archive/refs/tags/paradigm-2.9.0.tar.gz",
        sha256="ca86b755facaf5a00a7883764afecf2b3553461e6bc4a74aea756c7f32c832f3",
        destination="",
        placement="paradigm-src",
        when="@1.4.0",
    )

    @run_before("cmake")
    def install_paradigm_submodule(self):
        dest = join_path(self.stage.source_path, "external", "paradigm")
        if os.path.isdir(dest):
            shutil.rmtree(dest)
        shutil.copytree(join_path(self.stage.source_path, "paradigm-src"), dest)

    def cmake_args(self):
        args = [
            self.define_from_variant("CWP_ENABLE_Fortran", "fortran"),
            self.define_from_variant("CWP_ENABLE_PYTHON_BINDINGS", "python"),
            self.define_from_variant("CWP_ENABLE_SHARED", "shared"),
            self.define("CWP_ENABLE_STATIC", not self.spec.satisfies("+shared")),
            self.define("CWP_ENABLE_HIDE_PDM_SYMBOLS", self.spec.satisfies("+shared")),
            self.define("CWP_ENABLE_TESTS", self.run_tests),
            self.define("CWP_ENABLE_DOCUMENTATION", False),
            self.define("CWP_ENABLE_TRAINING", False),
        ]
        if self.spec.satisfies("+python"):
            args.append(self.define("Python_EXECUTABLE", self.spec["python"].command.path))
        return args

    def setup_build_environment(self, env: EnvironmentModifications) -> None:
        # Some tests (e.g. the mixed C/Fortran/Python callback tutorial) launch
        # python directly and need the not yet installed modules. Without this
        # the Python ranks die at import and the other ranks hang forever.
        if self.spec.satisfies("+python") and self.run_tests:
            build_dir = join_path(self.stage.path, f"spack-build-{self.spec.dag_hash(7)}")
            env.prepend_path("PYTHONPATH", join_path(build_dir, "Cython"))

    def setup_run_environment(self, env: EnvironmentModifications) -> None:
        if self.spec.satisfies("+python"):
            env.prepend_path(
                "PYTHONPATH",
                join_path(
                    self.prefix.lib,
                    f"python{self.spec['python'].version.up_to(2)}",
                    "site-packages",
                ),
            )
