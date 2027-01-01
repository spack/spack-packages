# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems import autotools, cmake
from spack_repo.builtin.build_systems.autotools import AutotoolsPackage
from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Moab(CMakePackage, AutotoolsPackage):
    """MOAB is a component for representing and evaluating mesh
    data. MOAB can store structured and unstructured mesh, consisting
    of elements in the finite element 'zoo.' The functional interface
    to MOAB is simple yet powerful, allowing the representation of
    many types of metadata commonly found on the mesh. MOAB is
    optimized for efficiency in space and time, based on access to
    mesh in chunks rather than through individual entities, while also
    versatile enough to support individual entity access."""

    homepage = "https://sigma.mcs.anl.gov/moab-library"
    git = "https://bitbucket.org/fathomteam/moab.git"
    url = "https://web.cels.anl.gov/projects/sigma/downloads/moab/moab-5.6.0.tar.gz"

    maintainers("vijaysm", "xylar", "andrewdnolan")

    license("LGPL-3.0-only")

    version("develop", branch="develop")
    version("master", branch="master")
    # 5.6.0 and later come from Bitbucket's archives of the release tags (see url_for_version)
    version("5.7.0", sha256="256a573bd34d35fcc89904cd9322e2461815c0a102d626189a281a2ae90a13b3")
    version("5.6.0", sha256="db7ad8a2d0069b8446225ec7fb71e034a0e8698508680804965c95c3b1bb944e")
    version("5.5.1", sha256="67b6ed3a13c235cec16f60f8f46f9bf0371fd321cf36dea113d0e09f09d0d438")
    version("5.5.0", sha256="58969f8a1b209ec9036c08c53a6b7078b368eb3bf99d0368a4de5a2f2a8db678")
    version("5.4.1", sha256="3625e25321bf37f88d98438f5d56c280b2774172602d8b6eb6c34eedf37686fc")
    version("5.4.0", sha256="a30d2a1911fbf214ae0175b0856e0475c0077dc51ea5914c850d631155a72952")
    version("5.3.1", sha256="2404fab2d84f87be72b57cfef5ea237bfa444aaca059e66a158f22134956fe54")
    version("5.3.0", sha256="51c31ccbcaa76d9658a44452b9a39f076b795b27a1c9f408fc3d0eea97e032ef")
    version("5.2.1", sha256="60d31762be3f0e5c89416c764e844ec88dac294169b59a5ead3c316b50f85c29")
    version("5.2.0", sha256="805ed3546deff39e076be4d1f68aba1cf0dda8c34ce43e1fc179d1aff57c5d5d")
    version("5.1.0", sha256="0371fc25d2594589e95700739f01614f097b6157fb6023ed8995e582726ca658")
    version("5.0.0", sha256="df5d5eb8c0d0dbb046de2e60aa611f276cbf007c9226c44a24ed19c570244e64")
    version("4.9.2", sha256="26611b8cc24f6b7df52eb4ecbd31523d61523da0524b5a2d066a7656e2e82ac5")
    version("4.9.1", sha256="b26cee46c096157323cafe047ad58616e16ebdb1e06caf6878673817cb4410cf")
    version("4.9.0", sha256="267a7c05da847e4ea856db2c649a5484fb7bdc132ab56721ca50ee69a7389f4d")
    version("4.8.2", sha256="b105cff42930058dc14eabb9a25e979df7289b175732fe319d2494e83e09e968")

    # MOAB is retiring its autotools build. 5.6.0 is the first release
    # whose CMake build offers the same features as its autotools build.
    build_system(
        conditional("cmake", when="@5.6:"), conditional("autotools", when="@:5.5"), default="cmake"
    )

    variant("mpi", default=True, description="Enable MPI parallelism support")
    variant("hdf5", default=True, description="Enable the HDF5 (default I/O) format")
    variant("netcdf", default=False, description="Enable the ExodusII reader/writer support")
    variant("pnetcdf", default=False, description="Enable parallel-Netcdf library support")
    variant("zoltan", default=True, description="Enable Zoltan partitioner support")
    variant("eigen", default=True, description="Enable Eigen template library for linear algebra")
    variant("metis", default=False, description="Enable Metis partitioner")
    variant("parmetis", default=False, description="Enable Parmetis partitioner")
    # The CMake build always builds mbcoupler when MPI is enabled
    variant(
        "coupler",
        default=False,
        when="build_system=autotools",
        description="Enable mbcoupler tool",
    )
    # MOAB 5.6.0 removed CGM, iRel and FBiGeom
    variant("cgm", default=False, when="@:5.5", description="Enable the Common Geometry Module")
    variant("irel", default=False, when="@:5.5", description="Enable iRel interface")
    variant("fbigeom", default=False, when="@:5.5", description="Enable FBiGeom interface")
    # DagMC was split out of MOAB after 4.9.2
    variant("dagmc", default=False, when="@:4", description="Enable DagMC tool")
    variant(
        "tempest", default=False, when="@5.1: +hdf5 +netcdf", description="Enable mbtempest tool"
    )

    # With CMake, use build_type=Debug instead
    variant(
        "debug",
        default=False,
        when="build_system=autotools",
        description="Enable debug symbols in libraries",
    )
    variant("shared", default=False, description="Enables the build of shared libraries")
    # The CMake build only uses BLAS and LAPACK when Fortran is enabled
    # https://github.com/sigma-toolkit/MOAB/pull/997
    variant("fortran", default=False, when="@:5.5", description="Enable Fortran support")
    variant("fortran", default=True, when="@5.6:", description="Enable Fortran support")

    conflicts("+irel", when="~cgm")
    conflicts("+pnetcdf", when="~mpi")
    conflicts("+parmetis", when="~mpi")
    conflicts("+coupler", when="~mpi")
    # https://github.com/sigma-toolkit/MOAB/pull/997
    conflicts(
        "~fortran",
        when="+tempest build_system=cmake",
        msg="TempestRemap needs LAPACK, which MOAB's CMake build only uses with +fortran",
    )

    # There are many possible variants for MOAB. Here are examples for
    # two of them:
    #
    # variant('vtk', default=False, description='Enable VTK support')
    # variant('cgns', default=False, description='Enable CGNS support')
    # depends_on('cgns', when='+cgns')
    # depends_on('vtk', when='+vtk')

    depends_on("c", type="build")  # generated
    depends_on("cxx", type="build")  # generated
    depends_on("fortran", type="build")  # generated

    with when("build_system=autotools"):
        depends_on("autoconf", type="build", when="@5.0.1:")
        depends_on("automake", type="build", when="@5.0.1:")
        depends_on("libtool", type="build", when="@5.0.1:")
        depends_on("m4", type="build", when="@5.0.1:")
    with when("build_system=cmake"):
        depends_on("cmake@3.15:", type="build")
        depends_on("cmake@3.20:", type="build", when="@5.7:")
        depends_on("git", type="build", when="@5.7:")
        depends_on("perl", type="build", when="@5.7:")
    depends_on("blas", when="build_system=autotools")
    depends_on("lapack", when="build_system=autotools")
    depends_on("blas", when="build_system=cmake +fortran")
    depends_on("lapack", when="build_system=cmake +fortran")
    depends_on("mpi", when="+mpi")
    depends_on("hdf5", when="+hdf5")
    depends_on("hdf5+mpi", when="+hdf5+mpi")
    with when("+hdf5 build_system=cmake"):
        # MOAB's CMake build asks FindHDF5 for the high-level library
        depends_on("hdf5+hl")
        # and stops if it finds parallel HDF5 without MPI
        depends_on("hdf5~mpi", when="~mpi")
    depends_on("netcdf-c", when="+netcdf")
    depends_on("parallel-netcdf", when="+pnetcdf")
    depends_on("cgm", when="+cgm")
    depends_on("metis", when="+metis")
    depends_on("parmetis", when="+parmetis")
    # MOAB enables the C++14 that Eigen 5 requires only from 5.7.0
    depends_on("eigen@:3", when="@:5.6 +eigen")
    depends_on("eigen@3.4:", when="@5.7: +eigen")
    # FIXME it seems that zoltan needs to be built without fortran
    depends_on("zoltan~fortran", when="+zoltan")
    with when("+tempest"):
        depends_on("tempestremap@2.2", when="@5.5:")
        depends_on("tempestremap@2.1.6", when="@5.4")
        depends_on("tempestremap@2.1.1", when="@5.3.1")
        depends_on("tempestremap@2.1.0", when="@5.3.0")
        depends_on("tempestremap@2.0.5", when="@5.2.1")
        depends_on("tempestremap@2.0.3", when="@5.2.0")
        depends_on("tempestremap@2.0.2", when="@5.1.0")
        depends_on("eigen@:3", when="@:5.6")
        depends_on("eigen@3.4:", when="@5.7:")

    patch("tools-492.patch", when="@4.9.2")
    # Find Eigen 5 as well as Eigen 3.4
    # https://github.com/sigma-toolkit/MOAB/pull/998
    patch("cmake-find-eigen5-5.7.0.patch", when="@5.7.0")
    # Download the meshes the tests use only when the tests are built
    # https://github.com/sigma-toolkit/MOAB/pull/1004
    patch("cmake-download-meshes-only-for-tests-5.6.0.patch", when="@5.6.0")
    patch("cmake-download-meshes-only-for-tests-5.7.0.patch", when="@5.7.0")
    # Build DGMSolver, HiReconstruction and DataCoupler, as autotools does
    # https://github.com/sigma-toolkit/MOAB/pull/998
    patch("cmake-build-all-library-sources.patch", when="@5.6.0:5.7.0")

    def url_for_version(self, version):
        # The release tarballs are made by autotools and leave out files the
        # CMake build needs, so take the archive of the release tag instead.
        if version >= Version("5.6.0"):
            return f"https://bitbucket.org/fathomteam/moab/get/{version}.tar.gz"
        return f"https://web.cels.anl.gov/projects/sigma/downloads/moab/moab-{version}.tar.gz"


class CMakeBuilder(cmake.CMakeBuilder):
    def cmake_args(self):
        spec = self.spec

        args = [
            self.define("ENABLE_TESTING", self.pkg.run_tests),
            self.define("ENABLE_PYMOAB", False),
            self.define("ENABLE_CGNS", False),
            self.define("ENABLE_CPM", False),
            self.define("BUILD_DOCUMENTATION", False),
            self.define_from_variant("BUILD_SHARED_LIBS", "shared"),
            self.define_from_variant("ENABLE_FORTRAN", "fortran"),
            self.define_from_variant("ENABLE_BLASLAPACK", "fortran"),
        ]
        if spec.satisfies("+fortran"):
            args.extend(
                [
                    self.define("BLAS_LIBRARIES", spec["blas"].libs.joined(";")),
                    self.define("LAPACK_LIBRARIES", spec["lapack"].libs.joined(";")),
                ]
            )

        if spec.satisfies("+mpi"):
            mpi = spec["mpi"]
            # Build with the MPI wrappers, as the autotools build does: MOAB
            # records these compilers in the moab.make and MOABConfig.cmake
            # files it installs for downstream builds.
            args.extend(
                [
                    self.define("ENABLE_MPI", True),
                    self.define("CMAKE_C_COMPILER", mpi.mpicc),
                    self.define("CMAKE_CXX_COMPILER", mpi.mpicxx),
                    self.define("MPI_C_COMPILER", mpi.mpicc),
                    self.define("MPI_CXX_COMPILER", mpi.mpicxx),
                ]
            )
            if spec.satisfies("+fortran"):
                args.extend(
                    [
                        self.define("CMAKE_Fortran_COMPILER", mpi.mpifc),
                        self.define("MPI_Fortran_COMPILER", mpi.mpifc),
                    ]
                )
        else:
            args.append(self.define("ENABLE_MPI", False))

        # MOAB turns a package on whenever its <NAME>_DIR is set, so give a
        # location only for the packages that are enabled. ParMETIS is only
        # used when METIS is enabled too.
        packages = [
            ("HDF5", "hdf5", "+hdf5"),
            ("NETCDF", "netcdf-c", "+netcdf"),
            ("PNETCDF", "parallel-netcdf", "+pnetcdf"),
            ("METIS", "metis", "+metis"),
            ("PARMETIS", "parmetis", "+parmetis"),
            ("ZOLTAN", "zoltan", "+zoltan"),
            ("TEMPESTREMAP", "tempestremap", "+tempest"),
        ]
        for name, dep, variant in packages:
            enabled = spec.satisfies(variant) or (name == "METIS" and spec.satisfies("+parmetis"))
            args.append(self.define(f"ENABLE_{name}", enabled))
            if enabled:
                prefix_var = "HDF5_ROOT" if name == "HDF5" else f"{name}_DIR"
                args.append(self.define(prefix_var, spec[dep].prefix))

        if spec.satisfies("+hdf5"):
            args.extend(
                [
                    # MOABConfig.cmake can't find HDF5's own CMake package
                    # files, so have FindHDF5 use HDF5's compiler wrapper and
                    # give full library paths instead of HDF5's targets.
                    self.define("HDF5_NO_FIND_PACKAGE_CONFIG_FILE", True),
                    # Spack's h5cc (unlike h5pcc) also lists the high-level
                    # library, which MOAB asks for
                    self.define("HDF5_C_COMPILER_EXECUTABLE", spec["hdf5"].prefix.bin.h5cc),
                ]
            )

        # TempestRemap needs Eigen. MOAB 5.7.0 renamed ENABLE_EIGEN3 to ENABLE_EIGEN.
        eigen_option = "ENABLE_EIGEN" if spec.satisfies("@5.7:") else "ENABLE_EIGEN3"
        if spec.satisfies("+eigen") or spec.satisfies("+tempest"):
            args.extend(
                [
                    self.define(eigen_option, True),
                    self.define("EIGEN3_INCLUDE_DIR", spec["eigen"].prefix.include.eigen3),
                ]
            )
        else:
            args.append(self.define(eigen_option, False))

        return args


class AutotoolsBuilder(autotools.AutotoolsBuilder):
    @run_before("configure")
    def remove_march_native(self):
        filter_file("-march=native", "", self.configure_abs_path, string=True)

    def configure_args(self):
        spec = self.spec

        options = [
            "--enable-optimize",
            "--disable-vtkMOABReader",
            "--disable-mbtagprop",
            "--disable-mbmem",
            "--disable-spheredecomp",
            "--disable-mbsurfplot",
            "--disable-gsets",
            "--disable-mcnpmit",
            "--disable-refiner",
            "--disable-h5mtools",
            "--disable-mbcslam",
            "--with-pic",
            "--without-vtk",
        ]
        if "+mpi" in spec:
            options.extend(
                [
                    "--with-mpi=%s" % spec["mpi"].prefix,
                    "CXX=%s" % spec["mpi"].mpicxx,
                    "CC=%s" % spec["mpi"].mpicc,
                    "FC=%s" % spec["mpi"].mpifc,
                ]
            )
            if "+parmetis" in spec:
                options.append("--with-parmetis=%s" % spec["parmetis"].prefix)
            else:
                options.append("--without-parmetis")

        options.append("--with-blas=%s" % spec["blas"].libs.ld_flags)
        options.append("--with-lapack=%s" % spec["lapack"].libs.ld_flags)
        if "+eigen" in spec:
            options.append("--with-eigen3=%s" % spec["eigen"].prefix.include.eigen3)

        if "+hdf5" in spec:
            options.append("--with-hdf5=%s" % spec["hdf5"].prefix)
        else:
            options.append("--without-hdf5")

        if "+netcdf" in spec:
            options.append("--with-netcdf=%s" % spec["netcdf-c"].prefix)
        else:
            options.append("--without-netcdf")

        if "+pnetcdf" in spec:
            options.append("--with-pnetcdf=%s" % spec["parallel-netcdf"].prefix)
        else:
            options.append("--without-pnetcdf")

        if spec.satisfies("@:5.5"):
            if "+cgm" in spec:
                options.append("--with-cgm=%s" % spec["cgm"].prefix)
                if "+irel" in spec:
                    options.append("--enable-irel")
                else:
                    options.append("--disable-irel")
            else:
                options.append("--without-cgm")
            if "+fbigeom" in spec:
                options.append("--enable-fbigeom")
            else:
                options.append("--disable-fbigeom")

        if "+coupler" in spec:
            options.append("--enable-mbcoupler")
        else:
            options.append("--disable-mbcoupler")

        if spec.satisfies("@:4"):
            if "+dagmc" in spec:
                options.append("--enable-dagmc")
            else:
                options.append("--disable-dagmc")

        if "+metis" in spec:
            options.append("--with-metis=%s" % spec["metis"].prefix)
        else:
            options.append("--without-metis")

        if "+parmetis" in spec:
            options.append("--with-parmetis=%s" % spec["parmetis"].prefix)
        else:
            options.append("--without-parmetis")

        if "+zoltan" in spec:
            options.append("--with-zoltan=%s" % spec["zoltan"].prefix)
        else:
            options.append("--without-zoltan")

        if "+debug" in spec:
            options.append("--enable-debug")
        else:
            options.append("--disable-debug")

        # FIXME it seems that with cgm and shared, we have a link
        #   issue  in tools/geometry
        if "+shared" in spec:
            options.append("--enable-shared")
        else:
            options.append("--disable-shared")

        if "~fortran" in spec:
            options.append("--disable-fortran")
        else:
            options.append("--enable-fortran")

        if spec.satisfies("+tempest"):
            options.append("--with-tempestremap={}".format(spec["tempestremap"].prefix))
            options.append("--with-eigen3={}/include/eigen3".format(spec["eigen"].prefix))
        else:
            options.append("--without-tempestremap")
            options.append("--without-eigen3")

        return options

    # Run the install phase in parallel
    def install(self, pkg, spec, prefix):
        make("install", parallel=True)
