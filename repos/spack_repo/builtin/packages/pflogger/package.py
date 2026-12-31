# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Pflogger(CMakePackage):
    """A parallel Fortran logger (based on the design of the Python logger)"""

    homepage = "https://github.com/Goddard-Fortran-Ecosystem/pFlogger"
    url = "https://github.com/Goddard-Fortran-Ecosystem/pFlogger/archive/refs/tags/v1.6.1.tar.gz"
    list_url = "https://github.com/Goddard-Fortran-Ecosystem/pFlogger/tags"
    git = "https://github.com/Goddard-Fortran-Ecosystem/pFlogger.git"

    maintainers("mathomp4", "tclune")

    license("Apache-2.0", checked_by="mathomp4")

    version("develop", branch="develop")
    version("main", branch="main")

    version("1.21.0", sha256="f57c82d4a6a2c30dbd117fdf0528f084e8fa1a3e21c33a26cf6e3d42a5aa1a82")
    version("1.20.0", sha256="3082e4cca181b1622b548d36b8dab39d78db104945d4c781aa621f1ae8381fda")
    version("1.19.1", sha256="a4653af271fa32b16ee77dc25e867d40707912eb30d63954ffe9943a31ee16ec")
    version("1.18.1", sha256="e88bb22bc1212bdbfade87bc16ec3ba8306540ef66cd99f201633f86043c3f89")
    version("1.18.0", sha256="e4ccd77b4fbe49396f0659c2f3a82622ed7a3ad3d89574fda6783fc8cf6d6b3e")
    version("1.17.0", sha256="44dd57fd63a9036dc3ca0dee6847042468e5f39f776188a1d140847005e4f828")
    version("1.16.1", sha256="82ae8d008dda3984e12df3e92a61486a8f5c0b87182d54087f1d004ecc141fff")
    version("1.15.0", sha256="454f05731a3ba50c7ae3ef9463b642c53248ae84ccb3b93455ef2ae2b6858235")
    version("1.14.0", sha256="63422493136f66f61d5148b7b1d278b1e5ca76bd37c578e45e4ae0e967351823")
    version("1.13.2", sha256="934e573134f7f1a22b14eb582ea38dd68eb9dccb10526bfabe51229efe106352")
    version("1.13.1", sha256="d2246d1bf3e5186045ae84c52656168856f693f743700f473cf3d1c99eecae02")
    version("1.13.0", sha256="d46b61162496e227d2982bcdfe9b2c8af6a5734d0fbad9305b1a1547abeac06e")
    version("1.12.0", sha256="ff29b0ce4baf50675edb69c3c7493be5410839b5f81e3ce5405f04925503fb0d")
    version("1.11.0", sha256="bf197b6f223a75c7d3eee23888cdde204b5aea053c308852a3f8f677784b8899")
    version("1.10.0", sha256="8e25564699c0adcbe9a23fded6637668ce659480b39420be5a4c8181cd44ad53")
    version("1.9.5", sha256="baa3ebb83962f1b6c8c5b0413fe9d02411d3e379c76b8c190112e158c10ac0ac")
    version("1.9.3", sha256="f300fab515a25b728889ef6c2ab64aa90e7f94c98fd8190dd11a9b1ebd38117a")
    version("1.9.2", sha256="783879eb1326a911f6e22c016e8530644ed0d315660405f2b43df42ba8670acc")
    version("1.9.1", sha256="918965f5a748a3a62e54751578f5935a820407b988b8455f7f25c266b5b7fe3c")
    version("1.9.0", sha256="aacd9b7e188bee3a54a4e681adde32e3bd95bb556cbbbd2c725c81aca5008003")
    version("1.8.0", sha256="28ce9ac8af374253b6dfd8f53f8fd271c787d432645ec9bc6a5a01601dc56e19")
    version("1.6.1", sha256="114a15daa7994ab7d4eea463c3a9b8fe7df3da7d07a0004b5c40cf155e374916")

    variant(
        "build_type",
        default="Release",
        description="The build type to build",
        values=("Debug", "Release"),
    )

    variant("mpi", default=False, description="Enable MPI")

    depends_on("fortran", type="build")

    # pFlogger needs careful versioning to build
    depends_on("gftl@:1.5", when="@:1.6")
    depends_on("gftl-shared@:1.3", when="@:1.6")
    depends_on("yafyaml@1.0-beta5", when="@:1.6")

    depends_on("gftl@1.6:", when="@1.8:")
    depends_on("gftl-shared@1.4:", when="@1.8:")
    depends_on("yafyaml@1.0-beta8:", when="@1.8:")

    depends_on("gftl@1.8.1:", when="@1.9:")
    depends_on("gftl-shared@1.5:", when="@1.9:")
    depends_on("yafyaml@1.0.4:", when="@1.9:")

    depends_on("gftl@1.10.0:", when="@1.10:")
    depends_on("gftl-shared@1.6.0:", when="@1.10:")
    depends_on("yafyaml@1.1.0:", when="@1.10:")

    depends_on("yafyaml@1.3.0:", when="@1.13:")

    depends_on("gftl@1.16.0:", when="@1.17:")
    depends_on("gftl-shared@1.11.0:", when="@1.17:")
    depends_on("yafyaml@1.6.0:", when="@1.17:")

    depends_on("mpi", when="+mpi")

    # Using pFlogger with MPICH 4 is only supported from version 1.11
    conflicts("^mpich@4:", when="@:1.10")

    # pflogger only works with the Fujitsu compiler from 1.13.0 onwards
    conflicts(
        "%fj",
        when="@:1.12",
        msg="pFlogger only works with the Fujitsu compiler from version 1.13.0 onwards",
    )

    # https://community.intel.com/t5/Intel-Fortran-Compiler/Regression-with-fpp-2025-2-0/td-p/1703735
    conflicts(
        "%oneapi@2025.2",
        when="@:1.16.0",
        msg="oneAPI 2025.2 only works with pflogger 1.16.1 onwards",
    )

    # This is needed because for ifx 2025.2, we need to use cpp from GNU as fpp from oneapi
    # is broken. To pull that in, we need to say pflogger depends on C, even though it really
    # doesn't.
    depends_on("c", when="^intel-oneapi-compilers@2025.2", type="build")
    depends_on("gcc", when="^intel-oneapi-compilers@2025.2", type="build")

    @when("@1.16.1 ^intel-oneapi-compilers@2025.2")
    def patch(self):
        filter_file("_RC)", "rc=status); _VERIFY(status,'',rc)", "src/Config.F90", string=True)

    depends_on("cmake@3.12:3", type="build", when="@:1.16")
    depends_on("cmake@3.24:", type="build", when="@1.17:")

    conflicts("%fortran=gcc@:12", when="@1.20:", msg="pFlogger requires GCC 13 or newer")

    # LFortran support added in 1.21.0; requires LFortran >= 0.70
    conflicts(
        "%fortran=lfortran",
        when="@:1.20",
        msg="LFortran support was added in pFlogger 1.21.0",
    )
    conflicts(
        "%fortran=lfortran@:0.69",
        when="@1.21:",
        msg="pFlogger requires LFortran >= 0.70",
    )

    def cmake_args(self):
        spec = self.spec
        args = []

        if spec.satisfies("+mpi"):
            args.extend(["-DCMAKE_Fortran_COMPILER=%s" % spec["mpi"].mpifc])

        # From version 1.12 on, there is an `ENABLE_MPI` option that
        # defaults to `ON`. If we don't want MPI, we need to set it to
        # `OFF`
        if spec.satisfies("@1.12: ~mpi"):
            args.append("-DENABLE_MPI=OFF")

        return args
