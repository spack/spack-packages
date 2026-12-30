# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack_repo.builtin.build_systems.cuda import CudaPackage
from spack_repo.builtin.build_systems.python import PythonExtension, PythonPipBuilder
from spack_repo.builtin.build_systems.rocm import ROCmPackage

from spack.package import *


class PyAmrex(CMakePackage, PythonExtension, CudaPackage, ROCmPackage):
    """AMReX Python Bindings with pybind11"""

    homepage = "https://amrex-codes.github.io/amrex/"
    url = "https://github.com/AMReX-Codes/pyamrex/archive/refs/tags/26.12.tar.gz"
    git = "https://github.com/AMReX-Codes/pyamrex.git"

    maintainers("ax3l", "EZoni", "atmyers", "WeiqunZhang")

    tags = ["e4s", "hpsf"]

    license("BSD-3-Clause-LBNL")

    version("develop", branch="development")
    version("26.12", sha256="cefd8c83df09507e3cfb880a3e3fe5b4a84f906c1145b70f9eb1340b8de0a5bd")
    version("26.11", sha256="e018ce8ac9750f6c0aa0140b82c9cba21b88868c392e84660d786864cf66a273")
    version("26.10", sha256="47a2aed5522d0925d2ec4c7576945a35e974d1b8d3c84575a9548da747d23cf5")
    version("26.09", sha256="4d4e7fad1f7df16c45e2fdaeda368b60df0c289a6aa023793892c529a6478641")
    version("26.08", sha256="b99acb15ff90faa46337d544b10226c3055ef06e538f82a0d8ae247740923d1d")
    version("26.07", sha256="fd3fefff3c06f23fbad4426ba6b4222e89deaa648aff996fbaddbd15a73dd9a1")
    version("26.06", sha256="990526a64378066bf9a53a6268731c03cc4e12cf59804a1695447d9336e251d5")
    version("26.05", sha256="f61a4384b46feeffd095d56b1e636f49410aa74a5fbdbfec10a3f568aa1b0e24")
    version("26.04", sha256="0d17f27ca7463b9983a987629ea2c18e06a8e4d98b2b8c6affb7aacfe340690d")
    version("26.03", sha256="d6490ba75d3b9c71bbb73a15417d3238a0c0408e8ce63e3987c08ca85402c44b")
    version("26.02", sha256="a31cfe3fcd1ab4d80e7997fd888fb290c571050d22281eaa9b349c2ed74ec7bb")
    version("26.01", sha256="6df3717456d08b9af8537bea55f3a05b71667a42b4944ef9f8e9e56273559f4b")
    version("25.12", sha256="f47271d2b559650a8af02564f889e6b5792536fedf374fb54fb1d1edfa4052eb")
    version("25.11", sha256="87de39f435ba6d03bc69adb9cbcc7679da65ef0e4d6dcd60ab654a68220cbc1f")
    version("25.04", sha256="2c765d581f21170ea26a5eb50bdd2c9151d2dbed9f1002dc25e62f38ed6220c0")

    for v in [
        "develop",
        "26.12",
        "26.11",
        "26.10",
        "26.09",
        "26.08",
        "26.07",
        "26.06",
        "26.05",
        "26.04",
        "26.03",
        "26.02",
        "26.01",
        "25.12",
        "25.11",
        "25.04",
    ]:
        depends_on(f"amrex@{v}", when=f"@{v}", type=("build", "link"))

    variant(
        "dimensions",
        default="1,2,3",
        values=("1", "2", "3"),
        multi=True,
        description="Dimensionality",
    )
    # Spack defaults to False but pybind11 defaults to True (and IPO is highly
    # encouraged to be used with pybind11 projects)
    variant("ipo", default=True, description="CMake interprocedural optimization")
    variant("mpi", default=True, description="Build with MPI support")
    variant("openmp", default=False, description="Build with OpenMP support")
    variant(
        "precision",
        default="double",
        description="Real precision (double/single)",
        values=("single", "double"),
    )
    variant("simd", default=False, description="Enable SIMD support", when="@25.09:")
    variant("sycl", default=False, description="Enable SYCL backend")
    variant("tiny_profile", default=False, description="Enable tiny profiling")

    extends("python")

    depends_on("c", type="build")
    depends_on("cxx", type="build")

    depends_on("cmake@3.24:", type="build")
    depends_on("pkgconfig", type="build")  # amrex +fft
    depends_on("python@3.9:", type=("build", "run"))
    depends_on("python@3.11:", type=("build", "run"), when="@26.03:")
    depends_on("py-mpi4py@2.1.0:", type=("build", "run"), when="+mpi")
    depends_on("py-numpy@1.15:", type=("build", "run"))
    depends_on("py-packaging@23:", type="build")
    depends_on("py-pip@23:", type="build")
    depends_on("py-setuptools@42:", type="build")
    depends_on("py-pybind11@2.12.0:", type=("build", "link"))
    depends_on("py-pybind11@3.0.1:", type=("build", "link"), when="@25.08:")
    depends_on("py-pybind11@3.0.2:", type=("build", "link"), when="@26.03:")
    depends_on("py-wheel@0.40:", type="build")
    depends_on("vir-simd", type="build", when="+simd")

    # AMReX options
    #   required variants
    depends_on("amrex +shared +pic +particles")
    #   controllable variants
    with when("dimensions=1"):
        depends_on("amrex dimensions=1")
    with when("dimensions=2"):
        depends_on("amrex dimensions=2")
    with when("dimensions=3"):
        depends_on("amrex dimensions=3")
    with when("+mpi"):
        depends_on("amrex +mpi")
    with when("~mpi"):
        depends_on("amrex ~mpi")
    with when("+openmp"):
        depends_on("amrex +openmp")
    with when("~openmp"):
        depends_on("amrex ~openmp")
    with when("+tiny_profile"):
        depends_on("amrex +tiny_profile")
    with when("+cuda"):
        depends_on("amrex +cuda")
        # todo: how to forward cuda_arch?
    with when("~cuda"):
        depends_on("amrex ~cuda")
    with when("+rocm"):
        depends_on("amrex +rocm")
        # todo: how to forward amdgpu_target?
    with when("~rocm"):
        depends_on("amrex ~rocm")
    with when("+simd"):
        depends_on("amrex +simd")
    with when("~simd"):
        depends_on("amrex ~simd")
    with when("+sycl"):
        depends_on("amrex +sycl")
    with when("~sycl"):
        depends_on("amrex ~sycl")

    depends_on("py-pytest", type="test")
    depends_on("py-pandas", type="test")
    depends_on("py-cupy", type="test", when="+cuda")

    phases = ("cmake", "build", "install")
    build_targets = ["all", "pip_wheel", "pip_install_nodeps"]

    tests_src_dir = "tests/"

    def cmake_args(self):
        pip_args = PythonPipBuilder.std_args() + [f"--prefix={self.prefix}"]
        idx = pip_args.index("install")
        # Docs: https://pyamrex.readthedocs.io/en/24.10/install/cmake.html#build-options

        return [
            "-DpyAMReX_amrex_internal=OFF",
            "-DpyAMReX_pybind11_internal=OFF",
            "-DPY_PIP_OPTIONS=" + ";".join(pip_args[:idx]),
            "-DPY_PIP_INSTALL_OPTIONS=" + ";".join(pip_args[idx + 1 :]),
        ]

    def check(self):
        """Checks after the build phase"""
        pytest = which("pytest", required=True)
        pytest(join_path(self.stage.source_path, self.tests_src_dir))

    @run_after("install")
    def copy_test_sources(self):
        """Copy the example test files after the package is installed to an
        install test subdirectory for use during `spack test run`."""
        cache_extra_test_sources(self, [self.tests_src_dir])

    def test_pytest(self):
        """Perform smoke tests on the installed package."""
        test_dir = join_path(self.test_suite.current_test_cache_dir, self.tests_src_dir)
        with working_dir(test_dir):
            pytest = which("pytest", required=True)
            pytest()
