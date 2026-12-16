# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack_repo.builtin.build_systems.cuda import CudaPackage
from spack_repo.builtin.build_systems.rocm import ROCmPackage

from spack.package import *


class Xkblas(CMakePackage, CudaPackage, ROCmPackage):
    """
    XKBlas is a BLAS library for multi-GPUs servers similar to CUBLASXt but with
    higher performances especially when matrix dimensions becomes smaller.
    """

    homepage = "https://gitlab.inria.fr/xkblas/dev"
    url = "https://gitlab.inria.fr/xkblas/dev/-/archive/v0.6.1/dev-v0.6.1.tar.gz"
    git = "https://gitlab.inria.fr/xkblas/dev.git"

    maintainers("williampiat3", "jcortial-safran")

    license("CeCILL-C", checked_by="williampiat3")

    version("0.6.1", sha256="4258f4ce1e1088ae1b83a810109f7f8b2f1672672ccea7a2e39476d22dbf37e3")

    # Patch for CUDA 11+ compatibility: deviceOverlap was removed in CUDA 11.0
    patch("cuda-deviceoverlap.patch", when="+cuda")

    variant("mkl", default=False, description="Build with MKL support")
    variant("openblas", default=True, description="Build with OpenBLAS support")
    variant("cuda", default=True, description="Build with CUDA support")
    variant("rocm", default=False, description="Build with ROCm support")
    ## Only for grace hopper GPUs
    variant("unified", default=False, description="Build with unified memory support")
    variant("pkgconfig", default=False, description="Add pkgconfigs")

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("hwloc")
    depends_on("blas")
    requires("%blas=openblas", %blas=intel-oneapi-mkl", policy="one_of")

    depends_on("cuda@12.9.1:", when="+cuda")
    with when("+rocm"):
        depends_on("hip")
        depends_on("rocblas")
        depends_on("hipblas")

    conflicts(
        "+mkl",
        when="+openblas",
        msg="MKL and OpenBLAS support cannot be enabled at the same time.",
    )
    conflicts(
        "+cuda", when="+rocm", msg="CUDA and ROCm support cannot be enabled at the same time."
    )

    def cmake_args(self):
        args = [
            self.define_from_variant("KAAPI_USE_CUDA_RT", "cuda"),
            self.define_from_variant("KAAPI_USE_HIP", "rocm"),
            self.define("KAAPI_USE_MKL", self.spec.satisfies("%intel-oneapi-mkl")),
            self.define("KAAPI_USE_OPENBLAS", self.spec.satisfies("%openblas")),
            self.define_from_variant("ENABLE_KAAPI_UNIFIED", "unified"),
        ]
        if self.spec.satisfies("+openblas"):
            args.append(
                self.define(
                    "BLAS_LIBRARIES", join_path(self.spec["openblas"].prefix.lib, "libopenblas.so")
                )
            )
            args.append(self.define("BLAS_INCLUDE_DIRS", self.spec["openblas"].prefix.include))
        args.append(self.define("KAAPI_BUILD_TESTING", self.run_tests))
        return args

    @run_after("build")
    @on_package_attributes(run_tests=True)
    def run_xkblas_tests(self):
        test_dir = join_path(self.build_directory, "testing")
        script = join_path(test_dir, "run_tests")
        copy(join_path(self.stage.source_path, "testing", "run_tests"), script)
        with working_dir(test_dir):
            Executable(script)()

    @run_after("install", when="+pkgconfig")
    def create_pkgconfig(self):
        """Create unofficial pkgconfig files for xkblas libraries"""
        libdir = join_path(self.prefix, "lib")
        pkg_path = join_path(libdir, "pkgconfig")
        mkdirp(pkg_path)

        with open(join_path(pkg_path, "xkblas.pc"), "w") as f:
            f.write(
                "\n".join(
                    [
                        f"prefix={self.prefix}",
                        "exec_prefix=${prefix}",
                        "includedir=${prefix}/include",
                        "libdir=${exec_prefix}/lib",
                        "",
                        "Name: xkblas",
                        "Description: XKBlas is a BLAS library for multi-GPUs servers",
                        f"Version: {self.version}",
                        "Cflags: -I${includedir}",
                        "Libs: -L${libdir} -lkaapi -lxkblas",
                    ]
                )
            )
