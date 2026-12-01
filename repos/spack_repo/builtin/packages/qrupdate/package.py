# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

import os
import sys

from spack_repo.builtin.build_systems import cmake, makefile
from spack_repo.builtin.build_systems.sourceforge import SourceforgePackage

from spack.package import *


class Qrupdate(cmake.CMakePackage, makefile.MakefilePackage, SourceforgePackage):
    """qrupdate is a Fortran library for fast updates of QR and
    Cholesky decompositions.
    """

    homepage = "https://sourceforge.net/projects/qrupdate/"

    maintainers("robertexternbrink")

    sourceforge_mirror_path = "qrupdate/qrupdate-1.1.2.tar.gz"

    license("GPL-3.0-only")

    version(
        "1.3.1",
        sha256="60135331193b79aba13de71dfb025bb8cd2508e64dabdea3442925a84e6c55ea",
        url="https://github.com/mpimd-csc/qrupdate-ng/archive/refs/tags/v1.3.1.tar.gz",
    )
    version("1.1.2", sha256="e2a1c711dc8ebc418e21195833814cb2f84b878b90a2774365f0166402308e08")

    build_system(
        conditional("cmake", when="@1.3.1:"),
        conditional("makefile", when="@:1.1.2"),
        default="cmake",
    )

    depends_on("fortran", type="build")  # generated
    with when("build_system=cmake"):
        depends_on("c", type="build")
        depends_on("cmake@3.20:", type="build")
        depends_on("cmake@3.22:", type="build", when="^[virtuals=lapack] openblas+ilp64")
        depends_on("cmake@3.22:", type="build", when="^[virtuals=lapack] intel-oneapi-mkl+ilp64")

    depends_on("blas")
    depends_on("lapack")


class CMakeBuilder(cmake.CMakeBuilder):
    def cmake_args(self):
        ilp64 = self.spec.satisfies("^[virtuals=lapack] openblas+ilp64") or self.spec.satisfies(
            "^[virtuals=lapack] intel-oneapi-mkl+ilp64"
        )
        return [
            self.define("BLAS_LIBRARIES", self.spec["blas"].libs.libraries),
            self.define("LAPACK_LIBRARIES", self.spec["lapack"].libs.libraries),
            self.define("INTEGER8", ilp64),
        ]


class MakefileBuilder(makefile.MakefileBuilder):
    def edit(self, pkg, spec, prefix):
        # BSD "install" does not understand GNU -D flag.
        # We will create the parent directory ourselves.
        if sys.platform == "darwin":
            makefile = FileFilter("src/Makefile")
            makefile.filter("-D", "")

        # Concurrent (parallel) Compilation requires calling $(MAKE) not make
        makefile = FileFilter("Makefile")
        makefile.filter("make", "$(MAKE)")

        # We may like to compile with any Fortran compiler, not always gfortran
        makefile = FileFilter("Makeconf")
        makefile.filter("FC=gfortran", "FC ?= gfortran")

        return

    # The Makefile does not take the simple "make" rule
    def build(self, pkg, spec, prefix):
        lapack_blas = spec["lapack"].libs + spec["blas"].libs

        make_args = [f"BLAS={lapack_blas.ld_flags}", f"LAPACK={lapack_blas.ld_flags}"]

        # If 64-bit BLAS is used:
        if spec.satisfies("^[virtuals=lapack] openblas+ilp64") or spec.satisfies(
            "^[virtuals=lapack] intel-oneapi-mkl+ilp64"
        ):
            if spec.satisfies("%intel") or spec.satisfies("%oneapi") or spec.satisfies("%nvhpc"):
                # 64bits integer for ifort and nvfortran are promoted by:
                make_args.append("FFLAGS=-i8")
            else:
                make_args.append("FFLAGS=-fdefault-integer-8")

        # Build static and dynamic libraries:
        make("lib", "solib", *make_args)

    def install(self, pkg, spec, prefix):
        # "INSTALL" confuses "make install" on case-insensitive filesystems:
        if os.path.isfile("INSTALL"):
            os.remove("INSTALL")

        # Create lib folder:
        if sys.platform == "darwin":
            mkdirp(prefix.lib)

        make("install", "PREFIX=%s" % prefix)

    @run_after("install")
    def fix_darwin_install(self):
        # The shared libraries are not installed correctly on Darwin:
        if sys.platform == "darwin":
            fix_darwin_install_name(self.prefix.lib)
