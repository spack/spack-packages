# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

import os

from spack_repo.builtin.build_systems import cmake, makefile

from spack.package import *


class Wannier90(makefile.MakefilePackage, cmake.CMakePackage):
    """Wannier90 calculates maximally-localised Wannier functions (MLWFs).

    Wannier90 is released under the GNU General Public License.
    """

    maintainers("robertexternbrink")

    # Use Makefile for @:3 and CMake for @4:
    # Makefile is technically supported for @4: but due to several changes,
    # this is not currently implemented/supported by the Spack package
    build_system(
        conditional("makefile", when="@:3"),
        conditional("cmake", when="@4:"),
        default="cmake",
    )

    homepage = "https://wannier.org"
    url = "https://github.com/wannier-developers/wannier90/archive/v3.1.0.tar.gz"
    git = "https://github.com/wannier-developers/wannier90.git"

    license("GPL-2.0-or-later", when="@:3", checked_by="RMeli")
    license("LGPL-2.1-or-later", when="@4:", checked_by="RMeli")

    tags = ["e4s"]

    version("develop", branch="develop")
    version("4.0.4", sha256="3e54227eb3ca7e49c13a930d6613214ad774a907b851a4f7cc5d99ea218ef98d")
    version(
        "4.0.2",
        sha256="2d48b371eefa8b58a6c8088c1bdffc13fe3e761111e15c8566e2ee055d8bcdb0",
    )
    version(
        "3.1.0",
        sha256="40651a9832eb93dec20a8360dd535262c261c34e13c41b6755fa6915c936b254",
    )
    version(
        "3.0.0",
        sha256="f196e441dcd7b67159a1d09d2d7de2893b011a9f03aab6b30c4703ecbf20fe5b",
    )
    version(
        "2.1.0",
        sha256="ee90108d4bc4aa6a1cf16d72abebcb3087cf6c1007d22dda269eb7e7076bddca",
    )
    version(
        "2.0.1",
        sha256="05ea7cd421a219ce19d379ad6ae3d9b1a84be4ffb367506ffdfab1e729309e94",
    )

    variant("shared", default=True, description="Builds a shared version of the library")
    variant("mpi", default=True, description="Build parallel version of Wannier90")
    variant(
        "pic",
        default=True,
        description="Build position independent code",
        when="build_system=cmake",
    )

    depends_on("c", type="build")
    depends_on("fortran", type="build")

    depends_on("cmake@3.25:", type="build", when="build_system=cmake")

    depends_on("mpi", when="+mpi")
    depends_on("lapack")
    depends_on("blas")

    @property
    def libs(self):
        return find_libraries("libwannier", self.prefix, shared=True, recursive=True)

    def url_for_version(self, version):
        if version >= Version("2.1"):
            url = "https://github.com/wannier-developers/wannier90/archive/v{0}.tar.gz"
        else:
            url = "https://wannier.org/code/wannier90-{0}.tar.gz"
        return url.format(version)


class CMakeBuilder(cmake.CMakeBuilder):
    def cmake_args(self):
        args = [
            self.define_from_variant("WANNIER90_MPI", "mpi"),
            self.define_from_variant("WANNIER90_SHARED_LIBS", "shared"),
            self.define_from_variant("CMAKE_POSITION_INDEPENDENT_CODE", "pic"),
            self.define("WANNIER90_INSTALL", True),
            self.define("WANNIER90_TEST", False),
            self.define("BLA_SIZEOF_INTEGER", 8 if "+ilp64" in self.spec["blas"] else 4),
            self.define("BLAS_LIBRARIES", self.spec["blas"].libs.joined(";")),
            self.define("LAPACK_LIBRARIES", self.spec["lapack"].libs.joined(";")),
        ]
        if "+mpi" in self.spec:
            args.append(self.define("MPI_Fortran_COMPILER", self.spec["mpi"].mpifc))
        return args


class MakefileBuilder(makefile.MakefileBuilder):
    parallel = False

    @property
    def build_targets(self):
        targets = []
        if "@:2" in self.spec:
            targets = ["lib", "wannier", "post", "w90chk2chk", "w90vdw", "w90pov"]
        if "@3" in self.spec:
            targets = ["wannier", "post", "lib", "w90chk2chk", "w90vdw"]
            if "+shared" in self.spec:
                targets.append("dynlib")

        return targets

    @property
    def makefile_name(self):
        # Version 2.0.1 uses make.sys,
        # other verions use make.inc
        if self.spec.satisfies("@2.0.1"):
            filename = "make.sys"
        else:
            filename = "make.inc"

        abspath = join_path(self.stage.source_path, filename)
        return abspath

    def edit(self, pkg, spec, prefix):
        lapack = self.spec["lapack"].libs
        blas = self.spec["blas"].libs

        if self.spec.satisfies("+mpi"):
            mpi = self.spec["mpi"].libs

            substitutions = {
                "@F90": spack_fc,
                "@MPIF90": self.spec["mpi"].mpifc,
                "@LIBS": (lapack + blas + mpi).joined(),
            }
        else:
            substitutions = {
                "@F90": spack_fc,
                "@LIBS": (lapack + blas).joined(),
                "@MPIF90": "",
                "COMMS=mpi": "",
            }

        template = join_path(os.path.dirname(__file__), "make.sys")

        copy(template, self.makefile_name)
        for key, value in substitutions.items():
            filter_file(key, value, self.makefile_name)

        if self.spec.satisfies("%gcc@10:"):
            fflags = ["-fallow-argument-mismatch"]
            filter_file(r"(^FCOPTS=.*)", r"\1 {0}".format(" ".join(fflags)), self.makefile_name)

        if "@:2 +shared" in self.spec:
            # this is to build a .shared wannier90 library
            filter_file(
                "LIBRARY = ../../libwannier.a",
                "LIBRARY = ../../libwannier." + dso_suffix,
                join_path(self.stage.source_path, "src/Makefile.2"),
            )
            filter_file(
                "parameters.o kmesh.o io.o comms.o "
                "utility.o get_oper.o constants.o "
                "postw90_common.o wan_ham.o spin.o "
                "dos.o berry.o kpath.o kslice.o "
                "boltzwann.o geninterp.o",
                "comms.o get_oper.o postw90_common.o "
                "wan_ham.o spin.o dos.o berry.o "
                "kpath.o kslice.o boltzwann.o geninterp.o",
                join_path(self.stage.source_path, "src/Makefile.2"),
            )
            filter_file(
                "../../wannier90.x: .*",
                "../../wannier90.x: $(OBJS) ../wannier_prog.F90 $(LIBRARY)",
                join_path(self.stage.source_path, "src/Makefile.2"),
            )
            filter_file(
                "../../postw90.x: $(OBJS_POST) $(POSTDIR)postw90.F90",
                "../../postw90.x: $(OBJS_POST) $(POSTDIR)postw90.F90 $(LIBRARY)",
                join_path(self.stage.source_path, "src/Makefile.2"),
                string=True,
            )
            filter_file(
                "$(COMPILER) ../wannier_prog.F90 $(LDOPTS) $(OBJS) $(LIBS) -o ../../wannier90.x",
                "$(COMPILER) -I../obj ../wannier_prog.F90 "
                "$(LDOPTS) -L../.. -lwannier "
                "-o ../../wannier90.x",
                join_path(self.stage.source_path, "src/Makefile.2"),
                string=True,
            )
            filter_file(
                "$(COMPILER) $(POSTDIR)postw90.F90 "
                "$(POSTOPTS) $(LDOPTS) "
                "$(OBJS_POST) "
                "$(LIBS) -o ../../postw90.x",
                "$(COMPILER) -I../obj $(POSTDIR)postw90.F90 "
                "$(POSTOPTS) $(LDOPTS) $(OBJS_POST) "
                "-L../.. -lwannier $(LIBS) -o ../../postw90.x",
                join_path(self.stage.source_path, "src/Makefile.2"),
                string=True,
            )
            filter_file(
                "$(AR) $(ARFLAGS) $(LIBRARY) $(OBJS2) $(OBJS)",
                "$(MPIF90) $(FCOPTS) -shared -o $(LIBRARY) $(OBJS2) $(OBJS) $(LIBS)",
                join_path(self.stage.source_path, "src/Makefile.2"),
                string=True,
            )

    def setup_build_environment(self, env: EnvironmentModifications) -> None:
        if self.spec.satisfies("+mpi"):
            env.set("MPIFC", self.prefix.bin.mpifc)

    def install(self, pkg, spec, prefix):
        mkdirp(self.prefix.bin)
        mkdirp(self.prefix.lib)
        if "+shared" in spec:
            mkdirp(self.prefix.modules)

        install(
            join_path(self.stage.source_path, "wannier90.x"),
            join_path(self.prefix.bin, "wannier90.x"),
        )

        install(
            join_path(self.stage.source_path, "postw90.x"),
            join_path(self.prefix.bin, "postw90.x"),
        )

        inst = []

        if "+shared" in spec:
            inst.append(f"libwannier.{dso_suffix}")

        # version 3 or 2 without the shared variant
        # also has a .a version of the library
        if "@3:" in spec or "~shared" in spec:
            inst.append("libwannier.a")

        for file in inst:
            install(
                join_path(self.stage.source_path, file),
                join_path(self.prefix.lib, file),
            )

        install(
            join_path(self.stage.source_path, "w90chk2chk.x"),
            join_path(self.prefix.bin, "w90chk2chk.x"),
        )

        install(
            join_path(self.stage.source_path, "utility", "w90vdw", "w90vdw.x"),
            join_path(self.prefix.bin, "w90vdw.x"),
        )

        if spec.satisfies("@:2"):
            install(
                join_path(self.stage.source_path, "utility", "w90pov", "w90pov"),
                join_path(self.prefix.bin, "w90pov"),
            )

        install_tree(
            join_path(self.stage.source_path, "pseudo"),
            join_path(self.prefix.bin, "pseudo"),
        )

        for file in find(join_path(self.stage.source_path, "src/obj"), "*.mod"):
            install(file, self.prefix.modules)
