# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPysam(PythonPackage):
    """A python module for reading, manipulating and writing genomic data
    sets."""

    homepage = "https://github.com/pysam-developers/pysam"
    pypi = "pysam/pysam-0.14.1.tar.gz"

    maintainers("robertexternbrink")

    license("MIT")

    version("0.24.0", sha256="db0f86c15532ef5dad263748324f45d9a639668e3497d8cabce54ef47a1a78d9")
    version("0.23.3", sha256="9ebcb1f004b296fd139b103ec6fd7e415e80f89f194eb7d0d972ac6d11bbaf24")
    version("0.21.0", sha256="5c9645ddd87668e36ff0a1966391e26f9c403bf85b1bc06c53fe2fcd592da2ce")
    version("0.19.1", sha256="dee403cbdf232170c1e11cc24c76e7dd748fc672ad38eb0414f3b9d569b1448f")
    version("0.18.0", sha256="1d6d49a0b3c626fae410a93d4c80583a8b5ddaacc9b46a080b250dbcebd30a59")
    version("0.15.3", sha256="a98dd0a164aa664b1ab30a36f653752f00e93c13deeb66868597f4b2a30f7265")
    version("0.15.2", sha256="d049efd91ed5b1af515aa30280bc9cb46a92ddd15d546c9b21ee68a6ed4055d9")
    version("0.15.1", sha256="658421124c2f3de1b7445e03ca8413df0077f67ea9980abdaab0d1b5f7a8936f")
    version("0.14.1", sha256="2e86f5228429d08975c8adb9030296699012a8deba8ba26cbfc09b374f792c97")
    version("0.7.7", sha256="c9f3018482eec99ee199dda3fdef2aa7424dde6574672a4c0d209a10985755cc")

    depends_on("c", type="build")  # generated

    depends_on("python@3.8:", type=("build", "run"))

    # pysam requires pkg-resources which is removed from setuptools in
    # version 82.0.0
    depends_on("py-setuptools@:80", when="@:0.24", type="build")
    depends_on("py-setuptools@59:", when="@0.21:", type="build")
    depends_on("py-setuptools", type="build")

    # pyproject.toml pins Cython>=3,<4 as of 0.24.0
    depends_on("py-cython@3", when="@0.24:", type="build")
    depends_on("py-cython@0.29.12:3", when="@0.23.3", type="build")
    depends_on("py-cython@0.29.30:2", when="@0.21", type="build")
    depends_on("py-cython@0.29.12:2", when="@0.18:0.19", type="build")
    depends_on("py-cython@0.21:2", when="@0.14:0.15", type="build")
    depends_on("py-cython@0.17:2", when="@0.7.7", type="build")

    depends_on("curl")
    depends_on("xz")

    depends_on("htslib@1.24", when="@0.24.0:")
    depends_on("htslib@1.21", when="@0.23.3")
    depends_on("htslib@1.17", when="@0.21.0")
    depends_on("htslib@1.15.1", when="@0.19.1")
    depends_on("htslib@1.14", when="@0.18.0")
    depends_on("htslib@1.9", when="@0.15")
    depends_on("htslib@1.7", when="@0.14.1")
    depends_on("htslib@:1.6", when="@:0.13")

    def setup_build_environment(self, env: EnvironmentModifications) -> None:
        env.set("LDFLAGS", self.spec["curl"].libs.search_flags)

        # this flag is supposed to be removed by cy_build.py, but for some reason isn't
        if self.spec.platform == "darwin":
            env.remove_flags("LDSHARED", "-bundle")

        # linking htslib, see:
        # http://pysam.readthedocs.org/en/latest/installation.html#external
        # https://github.com/pysam-developers/pysam/blob/v0.9.0/setup.py#L79
        env.set("HTSLIB_MODE", "external")
        env.set("HTSLIB_LIBRARY_DIR", self.spec["htslib"].libs.directories[0])
        env.set("HTSLIB_INCLUDE_DIR", self.spec["htslib"].headers.directories[0])
