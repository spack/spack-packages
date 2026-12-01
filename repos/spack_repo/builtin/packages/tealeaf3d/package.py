# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

import glob

from spack_repo.builtin.build_systems.makefile import MakefilePackage

from spack.package import *


class Tealeaf3d(MakefilePackage):
    """Proxy Application. TeaLeaf3D is a 3D implementation of a
    mini-app that solves the linear heat conduction equation on
    a spatially decomposed regularly grid using a 5 point stencil
    with implicit solvers.
    """

    homepage = "https://uk-mac.github.io/TeaLeaf3D"
    git = "https://github.com/UK-MAC/TeaLeaf3D_ref.git"
    benchmark = "TEALEAF3D"
    tags = ["proxy-app"]
    license("LGPL-3.0-only")
    version(
        "agreed-2018",
        commit="4192e51f01b1bf4f478793155491dfb2a909389a",
    )

    depends_on("c", type="build")  # generated
    depends_on("cxx", type="build")  # generated
    depends_on("fortran", type="build")  # generated

    depends_on("mpi")

    parallel = False

    @property
    def build_targets(self):
        flags = "-cpp -finit-local-zero"
        if self.spec.satisfies("%fortran=gcc@10:"):
            flags += " -fallow-argument-mismatch"
        return [
            "MPI_COMPILER={0}".format(self.spec["mpi"].mpifc),
            "C_MPI_COMPILER={0}".format(self.spec["mpi"].mpicc),
            "COMPILER=SPACK",
            f"FLAGS_SPACK={flags}",
            "CFLAGS_SPACK=-Wall",
        ]

    def install(self, spec, prefix):
        # Manual Installation
        mkdirp(prefix.bin)
        mkdirp(prefix.doc.tests)

        install("README.md", prefix.doc)
        install("tea_leaf", prefix.bin)
        install("tea.in", prefix.bin)

        for f in glob.glob("Benchmarks/*.in"):
            install(f, prefix.doc.tests)
