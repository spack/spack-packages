# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Libfci(CMakePackage):
    """libfci is a compact determinant full-CI solver library developed by Gerald Knizia,
    2010-2012, and packaged as a small C ABI for active-space embedding workflows. The
    original standalone driver accepted FCIDUMP-style Hamiltonians. The library interface
    bypasses file I/O and accepts dense active-space one- and two-electron matrices using
    CP2K's FCIDUMP conventions. The exported C entry point is libfci_solve. A compatibility
    wrapper named cp2k_fci_solve is also exported for older CP2K integration experiments."""

    maintainers("mkrack")

    homepage = "https://github.com/DCM-Uni-Paderborn/libfci"
    url = "https://www.cp2k.org/static/downloads/libfci-0.0.0.tar.gz"
    git = "https://github.com/DCM-Uni-Paderborn/libfci.git"

    license("LicenseRef-Knizia-Permissive", checked_by="mkrack")

    version("main", branch="main")
    version("0.3.1", sha256="96d2c1745cc8492c3edd954bb62dfaec84c2b97fa3b49469dca4b72684503dbc")
    version("0.2.0", sha256="7975bcaa55bae2de74ac99cff9d54c66fa2c5c27fdc30b9ff15542c91171cc11")
    version("0.1.1", sha256="4364282dc8043817e7404541a347350c6d5089ea91a70ad993a7b73ca7924577")
    version("0.1.0", sha256="63e8bd632e55f4b99dbaa3e905cdcd3c5dbc17aefdca1391b855f34a792bb29a")

    variant(
        "ensemble",
        default=False,
        description="Enable the zero-temperature ensemble solver",
        when="@0.2.0:",
    )
    variant("openmp", default=True, description="Build with OpenMP parallelisation support")
    variant("shared", default=True, description="Build shared libraries (otherwise static)")

    depends_on("cmake@3.16:", type="build")
    depends_on("cmake@3.24:", type="build", when="@0.2.0:")
    depends_on("cxx", type="build")

    depends_on("blas")
    # Only the 0.2 series needs Eigen. The ensemble solver uses BLAS and LAPACK from 0.3 on.
    depends_on("eigen@3.4:", type="build", when="@0.2+ensemble")
    depends_on("lapack")

    def url_for_version(self, version):
        if ver(version) >= Version("0.3"):
            return f"{self.homepage}/releases/download/v{version}/libfci-{version}.tar.gz"
        return super().url_for_version(version)

    def cmake_args(self):
        args = [
            self.define_from_variant("LIBFCI_USE_OPENMP", "openmp"),
            self.define_from_variant("BUILD_SHARED_LIBS", "shared"),
        ]
        if self.spec.satisfies("@0.2.0:"):
            args.append(self.define_from_variant("LIBFCI_ENABLE_ENSEMBLE", "ensemble"))
            args.append(self.define("BUILD_TESTING", self.run_tests))
        return args
