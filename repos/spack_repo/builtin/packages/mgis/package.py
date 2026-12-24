# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Mgis(CMakePackage):
    """
    The MFrontGenericInterfaceSupport project (MGIS) provides helper
    functions for various solvers to interact with behaviour written
    using MFront generic interface.

    MGIS is written in C++.
    Bindings are provided for C and fortran (2003).
    A FEniCS binding is also available.
    """

    homepage = "https://thelfer.github.io/mgis/web/index.html"
    url = "https://github.com/thelfer/MFrontGenericInterfaceSupport/archive/MFrontGenericInterfaceSupport-1.2.tar.gz"
    git = "https://github.com/thelfer/MFrontGenericInterfaceSupport.git"
    maintainers("thelfer", "trsxvz")

    license("LGPL-3.0-only OR CECILL-C")

    # development branches
    version("master", branch="master")
    version("rliv-3.2", branch="rliv-3.2")
    version("rliv-3.1", branch="rliv-3.1")
    version("rliv-3.0", branch="rliv-3.0")
    version("rliv-2.2", branch="rliv-2.2")
    version("rliv-2.1", branch="rliv-2.1")
    version("rliv-2.0", branch="rliv-2.0")
    version("rliv-1.2", branch="rliv-1.2")
    version("rliv-1.1", branch="rliv-1.1")
    version("rliv-1.0", branch="rliv-1.0")

    # Development versions used by the mfem-mgis package:
    version(
        "snapshot-for-mfemmgis-1.0.4",
        tag="MFrontGenericInterfaceSupport-3.2dev-MFEMMGIS-1.0.4",
        commit="4dfbe893e1a0a48a3ae32f1e3ded88008955c0a4",
    )
    version("snapshot-for-mfemmgis-1.0.1", commit="dbb7d911180046cfe1d86d90e104acc82a358429")
    version("snapshot-for-mfemmgis-1.0.0", commit="eb00a51e077aa5af2160fcb90f2cf61b97c16d2c")

    # released version
    version(
        "3.2.0",
        sha256="eb526f191cf25437a8398183a50c8264761489aa8d0fa3cedc82b63663031fb2",
        url="https://github.com/thelfer/MFrontGenericInterfaceSupport/archive/MFrontGenericInterfaceSupport-3.2.tar.gz",
    )
    version("3.1.1", sha256="ab8c0a7589a90701eda3651961987b422b5955e0403b8e775cbfff79fc33e38c")
    version("3.0.3", sha256="d6d8c4bbc9dc4febac1737d2e0f50608a589f3f0462724327eb910011e998940")
    version("2.2.3", sha256="35ec2306ea26d988e66cf87ab8b8a2057957dd875a740c8819a48814dbf6b2b2")
    version("2.1.2", sha256="06e79d3771bd9724fd518aaf9e90591d7eb3a33d99487b66474b7bbae7254d15")
    version("2.0.2", sha256="f8a0d88f313a418da6e1a796fa83fe70e0084d8a6c6c8bdad018141770963ede")

    with default_args(deprecated=True):
        version(
            "3.1.0",
            sha256="61afae1a367dbb150b24ca85f042efb15a77184a54a746f11c08d9b7cb9e94f3",
            url="https://github.com/thelfer/MFrontGenericInterfaceSupport/archive/MFrontGenericInterfaceSupport-3.1.tar.gz",
        )
        version("3.0.2", sha256="189b53789d4e2af3a69970880f5b1e90ff596ad3a71109ace69b2026333a8641")
        version("3.0.1", sha256="fb9a7f5008a43c70bdb1c4b80f32f7fd3e4274c912b93c36af7011d3c4f93039")
        version(
            "3.0.0",
            sha256="dae915201fd20848b69745dabda1a334eb242d823af600825b8b010ddc597640",
            url="https://github.com/thelfer/MFrontGenericInterfaceSupport/archive/MFrontGenericInterfaceSupport-3.0.tar.gz",
        )
        version("2.2.2", sha256="cd31a51939c5e15c880563ec738cf6801aa9142d5d2783607eb1400e992ef504")
        version("2.2.1", sha256="a0e6af65f5fd2237f39306354ef786eadb0c6bc6868c23e2681e04a83e629ad2")
        version(
            "2.2.0",
            sha256="b3776d7b3a534ca626525a42b97665f7660ae2b28ea57b3f53fd7e8538da1ceb",
            url="https://github.com/thelfer/MFrontGenericInterfaceSupport/archive/MFrontGenericInterfaceSupport-2.2.tar.gz",
        )
        version("2.1.1", sha256="3fb5500cdb855543403028e28b6418913b3067ab2509d254022a234ea59ed4a8")
        version(
            "2.1.0",
            sha256="f5b556aab130da0c423f395fe4c35d6bf509dd8fc958242f2e37ea788464aea9",
            url="https://github.com/thelfer/MFrontGenericInterfaceSupport/archive/MFrontGenericInterfaceSupport-2.1.tar.gz",
        )
        version("2.0.1", sha256="9850aa177d4a6e43faa1434968d2daad65aab2a9b7d64fa4eea51bd25c3d2c5c")
        version(
            "2.0.0",
            sha256="cb427d77f2c79423e969815b948a8b44da33a4370d1760e8c1e22a569f3585e2",
            url="https://github.com/thelfer/MFrontGenericInterfaceSupport/archive/MFrontGenericInterfaceSupport-2.0.tar.gz",
        )
        version("1.2.3", sha256="250bca538ad0806f0d3d3a0ee7410344de2c92f8d038a49f486acb69fa81362d")
        version("1.2.2", sha256="dc24e85cc90ec656ed707eef3d511317ad800915014d9e4e9cf8818b406586d5")
        version("1.2.1", sha256="a2d7cae3a24546adcf1d1bf7f13f012170d359370f5b6b2c1730b19eb507601d")
        version(
            "1.2.0",
            sha256="ed82ab91cbe17c00ef36578dbfcb4d1817d4c956619b7cccbea3e3f1a3b31940",
            url="https://github.com/thelfer/MFrontGenericInterfaceSupport/archive/MFrontGenericInterfaceSupport-1.2.tar.gz",
        )
        version("1.1.2", sha256="49b6a115f6ca758c1b29aa49e7f9940c36102edc2478c338de5f9fa6a13c0e95")
        version("1.1.1", sha256="ffd56841dfaefaf55ae4115252adba5030776935a775141d2511c4787d91950d")
        version(
            "1.1.0",
            sha256="06593d7a052678deaee87ef60b2213db7545c5be9823f261d3388b3978a0b7a5",
            url="https://github.com/thelfer/MFrontGenericInterfaceSupport/archive/MFrontGenericInterfaceSupport-1.1.tar.gz",
        )
        version("1.0.1", sha256="6102621455bc5d9b1591cd33e93b2e15a9572d2ce59ca6dfa30ba57ae1265c08")
        version(
            "1.0.0",
            sha256="279c98da00fa6855edf29c2b8f8bad6e7732298dc62ef67d028d6bbeaac043b3",
            url="https://github.com/thelfer/MFrontGenericInterfaceSupport/archive/MFrontGenericInterfaceSupport-1.0.tar.gz",
        )

    # variants
    variant("c", default=True, description="Enables c bindings")
    # the fortran bindings are disabled before 1.1.0, and 1.0.0 has no python bindings
    variant(
        "fortran",
        default=True,
        when="@1.1:,rliv-1.1:rliv-3.2,snapshot-for-mfemmgis-1.0.0:snapshot-for-mfemmgis-1.0.4",
        description="Enables fortran bindings",
    )
    variant(
        "python",
        default=True,
        when="@1.0.1:,rliv-1.0:rliv-3.2,snapshot-for-mfemmgis-1.0.0:snapshot-for-mfemmgis-1.0.4",
        description="Enables python bindings",
    )
    variant("static", default=False, description="Enables static libraries")

    with when("@3.1:,rliv-3.1:rliv-3.2,snapshot-for-mfemmgis-1.0.4"):
        variant("openmp", default=False, description="Enables openmp support")
        variant("mgis-function", default=True, description="Enables MGIS/Function")
        variant(
            "exception",
            default=False,
            description="use exceptions to report contract violation and error reporting",
        )

    # dependencies
    depends_on("c", type="build")  # generated
    depends_on("cxx", type="build")  # generated
    depends_on("fortran", type="build", when="+fortran")

    # 3.10 and 3.20 are declared by MGIS, the others are what it really needs
    with default_args(type="build"):
        # CMake package of Boost
        depends_on("cmake@3.3:", when="+python")
        # C++17
        depends_on("cmake@3.8:", when="@2.0.0:2.2.0")
        depends_on("cmake@3.10:", when="@2.0.2:2.0,2.1.2:2.1,2.2.1:2.2,rliv-1.0:rliv-2.2")
        # C++20
        depends_on(
            "cmake@3.12:",
            when="@3:,rliv-3.0:rliv-3.2,snapshot-for-mfemmgis-1.0.0:snapshot-for-mfemmgis-1.0.4",
        )
        # NumPy component of FindPython
        depends_on(
            "cmake@3.14:",
            when="@2.2.1:2.2,3.0.1:,rliv-2.2:rliv-3.2,snapshot-for-mfemmgis-1.0.4 +python",
        )
        # CMake package of pybind11
        depends_on("cmake@3.15:", when="+python ^py-pybind11@3.1:")
        depends_on("cmake@3.20:", when="@3.2:,rliv-3.2")

    # a release works with the TFEL release it was made for and with the
    # later patch releases of the same series, except 1.2.0 and 1.0.0
    depends_on("tfel@5.2.0:5.2", when="@3.2.0")
    depends_on("tfel@5.1.1:5.1", when="@3.1.1")
    depends_on("tfel@5.1.0:5.1", when="@3.1.0")
    depends_on("tfel@5.0.3:5.0", when="@3.0.3")
    depends_on("tfel@5.0.2:5.0", when="@3.0.2")
    depends_on("tfel@5.0.1:5.0", when="@3.0.1")
    depends_on("tfel@5.0.0:5.0", when="@3.0.0")
    depends_on("tfel@4.2.6:4.2", when="@2.2.3")
    depends_on("tfel@4.2.4:4.2", when="@2.2.2")
    depends_on("tfel@4.2.3:4.2", when="@2.2.1")
    depends_on("tfel@4.2.0:4.2", when="@2.2.0")
    depends_on("tfel@4.1.7:4.1", when="@2.1.2")
    depends_on("tfel@4.1.5:4.1", when="@2.1.1")
    depends_on("tfel@4.1.0:4.1", when="@2.1.0")
    depends_on("tfel@4.0.8:4.0", when="@2.0.2")
    depends_on("tfel@4.0.6:4.0", when="@2.0.1")
    depends_on("tfel@4.0.0:4.0", when="@2.0.0")
    depends_on("tfel@3.4.9:3.4", when="@1.2.3")
    depends_on("tfel@3.4.3:3.4", when="@1.2.2")
    depends_on("tfel@3.4.1:3.4", when="@1.2.1")
    depends_on("tfel@3.4.0", when="@1.2.0")
    depends_on("tfel@3.3.8:3.3", when="@1.1.2")
    depends_on("tfel@3.3.0:3.3", when="@1.1.1")
    depends_on("tfel@3.3.0:3.3", when="@1.1.0")
    depends_on("tfel@3.2.1:3.2", when="@1.0.1")
    depends_on("tfel@3.2.0", when="@1.0.0")
    depends_on("tfel@rliv-5.2", when="@rliv-3.2")
    depends_on("tfel@rliv-5.1", when="@rliv-3.1")
    depends_on("tfel@rliv-5.0", when="@rliv-3.0")
    depends_on("tfel@rliv-4.2", when="@rliv-2.2")
    depends_on("tfel@rliv-4.1", when="@rliv-2.1")
    depends_on("tfel@rliv-4.0", when="@rliv-2.0")
    depends_on("tfel@rliv-3.4", when="@rliv-1.2")
    depends_on("tfel@rliv-3.3", when="@rliv-1.1")
    depends_on("tfel@rliv-3.2", when="@rliv-1.0")
    depends_on("tfel@master", when="@master")
    depends_on("tfel@snapshot-for-mfemmgis-1.0.4", when="@snapshot-for-mfemmgis-1.0.4")
    depends_on("tfel@snapshot-for-mfemmgis-1.0.1", when="@snapshot-for-mfemmgis-1.0.1")
    depends_on("tfel@snapshot-for-mfemmgis-1.0.0", when="@snapshot-for-mfemmgis-1.0.0")

    depends_on("py-numpy", when="+python", type=("build", "link", "run"))
    # these versions use NPY_IN_ARRAY, removed in numpy 2
    depends_on("py-numpy@:1", when="@1.0.1,1.1.0:1.1.1 +python", type=("build", "link", "run"))

    with when("@3.1:,rliv-3.1:rliv-3.2,snapshot-for-mfemmgis-1.0.4"):
        depends_on("py-pybind11", when="+python", type=("build", "link", "run"))

    with when(
        "@1.0:3.0,rliv-1.0:rliv-3.0,snapshot-for-mfemmgis-1.0.0:snapshot-for-mfemmgis-1.0.1"
    ):
        depends_on("boost+python+numpy", when="+python", type=("build", "link", "run"))

    extends("python", when="+python")

    conflicts("+fortran", when="~c", msg="the fortran bindings require the c bindings")
    # C++20 headers
    conflicts(
        "%gcc@:9",
        when="@3:,rliv-3.0:rliv-3.2,snapshot-for-mfemmgis-1.0.0:snapshot-for-mfemmgis-1.0.4",
    )
    # C++20 ranges, only used by MGIS/Function in 3.1
    for _compiler in ("clang@:15", "oneapi@:2023.0"):
        conflicts(f"%{_compiler}", when="@3.2:,rliv-3.2")
        conflicts(f"%{_compiler}", when="@3.1,rliv-3.1 +mgis-function")
    # a GNU attribute before [[nodiscard]], chosen for clang older than 18
    for _compiler in ("clang@:17", "apple-clang@:17", "oneapi@:2024.0"):
        conflicts(f"%{_compiler}", when="@snapshot-for-mfemmgis-1.0.4")
    # the static targets are not defined correctly, fixed in 2.0.1 and 2.1.1
    conflicts(
        "+static",
        when="@1.0.0:2.0.0,2.1.0,rliv-1.0:rliv-1.2",
        msg="the static libraries of this version do not build",
    )

    # the installed CMake package links OpenMP without looking for it,
    # fixed on master and rliv-3.1
    patch(
        "https://github.com/thelfer/MFrontGenericInterfaceSupport/commit/112a1703bedfcb0441c88205892cdcc23560905c.patch?full_index=1",
        sha256="0c5e625337f1531e53c27380acbf9bab7fbf9ca740fcd270edc0886c77066f9d",
        when="@3.1.0,snapshot-for-mfemmgis-1.0.4 +openmp",
    )
    # the static library lacks the TFEL definition and libraries,
    # fixed in rliv-3.1 (thelfer/MFrontGenericInterfaceSupport#205)
    patch(
        "https://github.com/thelfer/MFrontGenericInterfaceSupport/commit/18fc681b972175477e23fa2a236ee0b03eb244c5.patch?full_index=1",
        sha256="4f9185d15585fbc60747c743685e225123f7bc83719d0c42625a793adb0ba5b0",
        when="@3.1.0 +static",
    )
    # <execution> is included without being used, and the one of GCC 10 does not
    # build with oneTBB, fixed on master and rliv-3.1
    patch(
        "https://github.com/thelfer/MFrontGenericInterfaceSupport/commit/3bc0284766d3b99880377f1cea7510e242a01dc8.patch?full_index=1",
        sha256="b69124f72c58ab921f18a0573bf2f4ebfadfc0c6c5984ccf86ef3188c378bd73",
        when="@3.1.0,snapshot-for-mfemmgis-1.0.4",
    )
    # wrapInitializeNumPy does not return a value, so importing
    # mgis.behaviour prints a numpy error, fixed in 1.1.0 and rliv-1.0
    patch(
        "https://github.com/thelfer/MFrontGenericInterfaceSupport/commit/f866c5cb2eb8e0ddcc0c47a3670c3a93a789a876.patch?full_index=1",
        sha256="8c4b33657ac53584715c05aead69efc8344f74f2166ee275e9683d582c3f1f2e",
        when="@1.0.1 +python",
    )

    def cmake_args(self):
        args = []

        args.append("-DUSE_EXTERNAL_COMPILER_FLAGS=ON")
        # 1.0.0 to 1.1.0 ignore the previous option and use -march=native
        args.append(self.define("enable-portable-build", True))
        args.append("-Denable-website=OFF")
        args.append("-Denable-doxygen-doc=OFF")
        args.append("-DTFEL_DIR={0}/share/tfel/cmake".format(self.spec["tfel"].prefix))
        args.append("-Denable-parallel-stl-algorithms=OFF")
        # MGIS uses any HDF5 and any pybind11-stubgen that it finds otherwise
        args.append(self.define("enable-hdf5-automatic-support", False))
        args.append(self.define("enable-pybind11-stubgen", False))
        args.append(self.define_from_variant("enable-openmp", "openmp"))
        args.append(self.define_from_variant("enable-exceptions", "exception"))
        args.append(self.define_from_variant("enable-mgis-function", "mgis-function"))

        for i in ["c", "fortran", "python"]:
            args.append(self.define_from_variant(f"enable-{i}-bindings", f"{i}"))

        if "+static" in self.spec:
            args.append("-Denable-static=ON")

        if not self.spec.satisfies("+python"):
            return args

        # adding path to python
        python = self.spec["python"]
        args.append("-DPYTHON_LIBRARY={0}".format(python.libs[0]))
        args.append("-DPYTHON_INCLUDE_DIR={0}".format(python.headers.directories[0]))
        args.append("-DPython_ADDITIONAL_VERSIONS={0}".format(python.version.up_to(2)))
        if self.spec.satisfies("@1.0.1"):
            # this version does not look for the numpy headers
            numpy = python.command("-c", "import numpy; print(numpy.get_include())", output=str)
            args.append(self.define("CMAKE_CXX_STANDARD_INCLUDE_DIRECTORIES", numpy.strip()))

        if "boost" in self.spec:
            # adding path to boost
            args.append("-DBOOST_ROOT={0}".format(self.spec["boost"].prefix))

        return args

    @property
    def cmake_prefix_paths(self):
        # before 3.2, the CMake package is only here, where find_package does not look
        return [self.prefix, self.prefix.share.mgis.cmake]

    def check(self):
        """skip target 'test' which doesn't build the test programs used by tests"""
        with working_dir(self.build_directory):
            if self.generator == "Unix Makefiles":
                self._if_make_target_execute("check")
            elif self.generator == "Ninja":
                self._if_ninja_target_execute("check")

    def setup_run_environment(self, env: EnvironmentModifications) -> None:
        # Requested by some users whose build system do not rely on RPATH
        env.append_path("LD_LIBRARY_PATH", self.prefix.lib)
