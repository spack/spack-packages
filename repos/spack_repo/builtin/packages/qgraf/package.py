# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.generic import Package

from spack.package import *


class Qgraf(Package):
    """Qgraf is a computer program that generates Feynman diagrams
    for various types of QFT models"""

    homepage = "http://cfif.ist.utl.pt/~paulo/qgraf.html"
    url = "http://anonymous:anonymous@qgraf.tecnico.ulisboa.pt/v3.4/qgraf-3.4.2.tgz"

    maintainers("robertexternbrink")

    tags = ["hep"]

    version(
        "3.6.11",
        sha256="02b7adf526d551be169e426aebe70e41dba20bc8c6c8d271106cc9529c73377e",
        url="http://www.cefema-gt.tecnico.ulisboa.pt/~paulo/qgraf-3.6.11.tgz",
    )
    version("3.4.2", sha256="cfc029fb871c78943865ef8b51ebcd3cd4428448b8816714b049669dfdeab8aa")

    depends_on("fortran", type="build")  # generated

    def install(self, spec, prefix):
        fortran = Executable(spack_fc)
        suffix = "f08" if spec.satisfies("@3.5:") else "f"
        fortran(f"qgraf-{spec.version}.{suffix}", "-o", "qgraf")
        mkdirp(prefix.bin)
        install("./qgraf", prefix.bin)
