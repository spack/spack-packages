# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)
import os

from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack_repo.builtin.build_systems.compiler import CompilerPackage

from spack.package import *


class Lfortran(CMakePackage, CompilerPackage):
    """Modern interactive LLVM-based Fortran compiler"""

    homepage = "https://lfortran.org"
    url = "https://github.com/lfortran/lfortran/releases/download/v0.49.0/lfortran-0.49.0.tar.gz"
    git = "https://github.com/lfortran/lfortran.git"

    maintainers("certik", "bonachea")
    license("BSD-3-Clause")
    provides("fortran")

    # The build process uses 'git describe --tags' to get the package version
    version("main", branch="main", get_full_repo=True)
    version("0.71.0", sha256="2b4f979c1f0862245c85c2d283957de92c8f15b3d625fde46e15dae5c25df961")
    version("0.70.1", sha256="fdb3933c3f0305a2a93fc6e43b331f44332f3de9132164b4c9518cbb20c1b627")
    version("0.70.0", sha256="1febdc0ada92518deb260a90ed5b8c61702855522788b96535b233e33916b741")
    version("0.69.0", sha256="d403dd190819f03b53ee2a2d0f1bc39e33a95f220fe43eaaa466ecdb5a2f060d")
    version("0.68.0", sha256="0fdb58f9e0f442530b274d001c7fcdf53a62ee65fa87b7ca26b96c56dd3c7d64")
    version("0.67.0", sha256="d9d9fa328c396e31707896cc1e2a4f80ffc70227ed7662b961a86c8c91547381")
    version("0.66.0", sha256="961d84f49d07951a279b7835e0f9864489a167a80a8c3c502a797fb6c61669c7")
    version("0.65.0", sha256="2be0b3806a18c15b55083fecd9930c5e9188832a01ed2b91614315939e705fb2")
    version("0.64.0", sha256="91fad2e020d046f2ec8db767584b487d982172798eb2de89788f111afa3a6b92")
    version("0.63.0", sha256="e5ad61bc0571ec572dec542913858a9d9a6142ae5023ffc9517e1b0dc15da98c")
    version("0.62.0", sha256="6b34221fa85ab2e3f102a73bcbf59125318f637bbb64da34fe1200425eed4788")
    version("0.61.0", sha256="e832c1d76c371da7a7e11ef9e7b686d9047788136dcfb20093da5dc165fcd20f")
    version("0.54.0", sha256="a46c44f8398ed0d14ca051a08982a3001642449c06a3be1c30944c3e027bbf51")
    version("0.49.0", sha256="a9225fd33d34ce786f72a964a1179579caff62dd176a6a1477d2594fecdc7cd6")
    version("0.30.0", sha256="aafdfbfe81d69ceb3650ae1cf9bcd8a1f1532d895bf88f3071fe9610859bcd6f")
    version(
        "0.19.0",
        sha256="d496f61d7133b624deb3562677c0cbf98e747262babd4ac010dbd3ab4303d805",
        url="https://lfortran.github.io/tarballs/release/lfortran-0.19.0.tar.gz",
    )

    variant("kokkos", default=True, description="Build with Kokkos support")
    variant("llvm", default=True, description="Build with LLVM support")
    variant("stacktrace", default=True, description="Build with stacktrace support")

    depends_on("c", type="build")
    depends_on("cxx", type="build")

    depends_on("python@3:", type="build", when="@main")
    depends_on("cmake", type="build")
    depends_on("cmake@3.22:", type="build", when="+kokkos")
    depends_on("kokkos", type=("build", "run"), when="+kokkos")
    depends_on("llvm@11:15", type=("build", "run"), when="@0.19.0+llvm")
    depends_on("llvm@11:16", type=("build", "run"), when="@0.30.0+llvm")
    depends_on("llvm@11:", type=("build", "run"), when="+llvm")
    depends_on("llvm@11:+lld", type=("build", "run"), when="@0.70:+llvm")
    depends_on("zlib-api")
    depends_on("re2c", type="build", when="@main")
    depends_on("bison@:3.4", type="build", when="@main")
    depends_on("binutils@2.38:", type="build", when="platform=linux")
    depends_on("zstd")
    depends_on("libunwind", when="platform=linux")

    def cmake_args(self):
        args = [
            self.define_from_variant("WITH_LLVM", "llvm"),
            self.define_from_variant("WITH_STACKTRACE", "stacktrace"),
            self.define_from_variant("WITH_KOKKOS", "kokkos"),
        ]

        # Only call bootstrap script for git checkout
        if self.spec.satisfies("@main"):
            args.append("-DLFORTRAN_BUILD_ALL=yes")

        return args

    # Use CompilerPackage to register this compiler class with Spack
    compiler_languages = ["fortran"]
    fortran_names = ["lfortran"]
    compiler_version_argument = "--version"
    compiler_version_regex = r"version:\s*([0-9.]+)"
    opt_flags = ["--fast"]  # -O<n> currently ignored
    debug_flags = ["-g"]
    rpath_arg = "-Wl,-rpath,"
    linker_arg = "-Wl,"
    pic_flag = "-fPIC"
    openmp_flag = "--openmp"
    verbose_flag = "-v"
    implicit_rpath_libs = ["liblfortran_runtime"]
    compiler_wrapper_link_paths = {"fortran": os.path.join("lfortran", "lfortran")}

    def _fortran_path(self):
        return str(self.spec.prefix.bin.lfortran)
