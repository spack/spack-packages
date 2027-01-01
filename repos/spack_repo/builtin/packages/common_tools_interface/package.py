# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.meson import MesonPackage

from spack.package import *


class CommonToolsInterface(MesonPackage):
    """Library for launching and connecting tool daemons alongside an HPC application.

    The Common Tools Interface (CTI) is an infrastructure framework for tool
    developers to launch, interact with, and run tool daemons alongside
    applications on HPC systems. CTI provides interfaces for application launch,
    registration, runtime inspection, file staging, and tool-daemon bootstrap. It
    abstracts workload-manager-specific details such as job launch, signal
    propagation, file transfer, and MPIR-aware placement so tool code can work
    across different environments.
    """

    homepage = "https://github.com/hpe/common-tools-interface"
    url = "https://github.com/HPE/common-tools-interface/archive/refs/tags/v2.23.1.tar.gz"

    maintainers("ardangelo", "johnlvogt")

    license("Linux-OpenIB", checked_by="johnlvogt")

    version("2.23.1", sha256="ef667f2fe3f8111ebed8d905d157cbb5a4a4e9ea44afebbb987959f469155db4")

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("meson", type="build")
    depends_on("ninja", type="build")
    depends_on("dyninst")
    depends_on("libarchive")
    depends_on("libssh2")
    depends_on("openssl")
    depends_on("boost")
    depends_on("googletest +gmock", type="build")

    # Requires C++20
    conflicts("%gcc@:10", msg="common-tools-interface requires C++20; use GCC 11 or newer")
