# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Saltfm(CMakePackage):
    """SALT-FM: A next generation LLVM-based Source Analysis Toolkit for performance
    instrumentation of HPC applications"""

    homepage = "https://github.com/ParaToolsInc/SALT-FM"
    url = "https://github.com/ParaToolsInc/SALT-FM/archive/refs/tags/v0.7.0.tar.gz"
    git = "https://github.com/ParaToolsInc/SALT-FM.git"

    maintainers("zbeekman", "wspear")

    license("Apache-2.0", checked_by="wspear")

    version("main", branch="main")

    version("0.7.0", sha256="b7dc596d763c1c6f3596ac476c469ab699ba19a65d63b789190cb7fdb00d44c6")
    version("0.6.0", sha256="6554dcf18a65c94c5a14be4217a9d8fd2e00f1cb18c92115b70618af27b251b4")
    version("0.5.0", sha256="124748eb14456fccae83935daef136d6f3f01b96be874e69725e875833b94c10")
    version("0.4.1", sha256="fe251f28cd44eeb71640b03d01d6201c935485b4794ba7bc2d92e7988a13d237")
    version("0.4.0", sha256="3c322326f0dfaa9f00f283d4d9be8c8fb991d1f081aca1c86451ceb92f2c9c4f")

    version("0.3.0", sha256="a80661ff5ca1cfdcab44deb42142c2aaf3cac0c366ac54639a7069e1cd67b4bd")
    version("0.2.0", sha256="3a4f9be700b31e4fb4627154642d334f83579ffcfdeb47d92c0f87e4bdc75ccf")

    depends_on("cxx", type="build")
    depends_on("c", type="build")

    variant(
        "flang", default=True, description="Build the Flang frontend plugin for Fortran support"
    )

    depends_on("cmake@3.23:", type="build")

    depends_on("llvm+clang+flang@19", type=("build", "link", "run"), when="@:0.3.0")

    depends_on("llvm@19:22 +clang", type=("build", "link", "run"), when="@0.4.0:0.5")
    depends_on("llvm@19:23 +clang", type=("build", "link", "run"), when="@0.6.0:")

    with when("+flang"):
        depends_on("llvm +flang", type=("build", "link", "run"))

    # To parse Fortran sources that use MPI, SALT-FM makes its own mpif.h and
    # MPI module files from the MPICH release that it pins.
    mpich_sha256 = "928c2f18d350a91443fe8024ad01ce2c6009e9c551e0a73e797fc567f119137d"
    with when("@0.7.0: +flang"):
        resource(
            name="mpich",
            url="https://www.mpich.org/static/downloads/5.0.2/mpich-5.0.2.tar.gz",
            sha256=mpich_sha256,
            placement="mpich",
        )
        # MPICH's configure needs Python 3 to write the Fortran module sources
        depends_on("python", type="build")

    def cmake_args(self):
        args = [
            self.define("BUILD_TESTING", self.run_tests),
            # SALT-FM builds its Flang plugin whenever it finds Flang in LLVM
            self.define("CMAKE_DISABLE_FIND_PACKAGE_Flang", self.spec.satisfies("~flang")),
        ]
        if self.spec.satisfies("@0.7.0: +flang"):
            # SALTMPI.cmake has the SHA-256 of the MPICH release that this SALT-FM version pins
            with open(join_path(self.stage.source_path, "cmake", "modules", "SALTMPI.cmake")) as f:
                resource_matches_pin = self.mpich_sha256 in f.read()
            mismatch = "The mpich resource is not the MPICH release that SALT-FM pins"
            if resource_matches_pin:
                args.append(self.define("SALT_MPICH", join_path(self.stage.source_path, "mpich")))
            elif self.spec.satisfies("@main"):
                tty.warn(f"{mismatch}. SALT-FM's CMake will try to download that release.")
            else:
                raise InstallError(
                    f"{mismatch} in cmake/modules/SALTMPI.cmake. Update the Spack resource."
                )
        return args
