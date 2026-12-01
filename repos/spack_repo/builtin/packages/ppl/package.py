# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.generic import Package

from spack.package import *


class Ppl(Package):
    """The Parma Polyhedra Library (PPL) provides numerical
    abstractions especially targeted at applications in the field of
    analysis and verification of complex systems. These abstractions
    include convex polyhedra, some special classes of polyhedra shapes
    that offer interesting complexity/precision tradeoffs, and grids
    which represent regularly spaced points that satisfy a set of
    linear congruence relations. The library also supports finite
    powersets and products of polyhedra and grids, a mixed integer
    linear programming problem solver using an exact-arithmetic
    version of the simplex algorithm, a parametric integer programming
    solver, and primitives for termination analysis via the automatic
    synthesis of linear ranking functions."""

    homepage = "https://bugseng.com/ppl"
    url = "https://support.bugseng.com/ppl/Download/ftp/releases/1.1/ppl-1.1.tar.gz"

    maintainers("robertexternbrink")

    license("AGPL-3.0-only", when="@2:")
    license("GPL-3.0-or-later", when="@:1")

    version("2.0", sha256="8f0927626e614abd7c5095fdb4a84b35af0f1c6399436cf250c0ac66ec2af00a")
    version("1.2", sha256="6bc36dd4a87abc429d8f9c00c53e334e5041a9b0857cfc00dbad6ef14294aac8")
    version("1.1", sha256="46f073c0626234f0b1a479356c0022fe5dc3c9cf10df1a246c9cde81f7cf284d")

    depends_on("c", type="build")  # generated
    depends_on("cxx", type="build")  # generated

    depends_on("gmp+cxx")
    depends_on("gmp@6.3.0:", when="@2:")
    depends_on("gmake", type="build")
    depends_on("m4", type="build", when="@2:")

    def install(self, spec, prefix):
        configure("--prefix=%s" % prefix, "--with-gmp=%s" % spec["gmp"].prefix)
        make()
        make("install")
