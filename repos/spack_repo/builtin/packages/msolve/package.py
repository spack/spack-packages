# Copyright Spack Project Developers. See COPYRIGHT file for details.
#

# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class Msolve(AutotoolsPackage):
    """msolve is an open-source C library for solving multivariate polynomial
    systems with rational or finite field coefficients. It provides algorithms
    for computing Gröbner bases, isolating real roots, and determining
    invariants such as the dimension and degree of the solution set, along with
    related tools for polynomial system solving."""

    homepage = "https://msolve.lip6.fr/"
    url = "https://github.com/algebraic-solving/msolve/archive/refs/tags/v0.9.3.tar.gz"

    maintainers("d-torrance")

    license("GPL-2.0-or-later", checked_by="d-torrance")

    version("0.12.0", sha256="59d2b3d6e9cc44e37c0fd2d9c545a2a56b0938fa0e59efade70c0584d3c6b7ba")
    version("0.11.0", sha256="0f4e8276cacc26eb6abef47982dcb39a6d98d17c5a20b34488d6fd8676d4822d")
    version("0.10.1", sha256="ce0743cc33d1dc8484193268d9220e8624ed015e521903b9228b3b38a5981291")
    version("0.10.0", sha256="213caf0d0e19447d0adbc3bc946c03ba5054da79495c207b9cd8577fddf86a4c")
    version("0.9.5", sha256="92b94775cd5a046de307e2ad0fc576d2631e43fbd0eb7749517a033d7e77ddf4")
    version("0.9.4", sha256="02572df81596ff1d06b5d841e3fa7652f7d7976ef021c80728bcf0b08824e30c")
    version("0.9.3", sha256="2e46b88b38abbe4e4937ef5fc4a90a006d1ff933ffa7563287b5d756de3bcf6e")

    depends_on("autoconf", type="build")
    depends_on("automake", type="build")
    depends_on("libtool", type="build")

    depends_on("c", type="build")

    depends_on("flint")
    depends_on("gmp")
    depends_on("mpfr")
