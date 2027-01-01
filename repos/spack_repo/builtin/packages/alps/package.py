# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

import os

from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack_repo.builtin.build_systems.python import PythonPipBuilder

from spack.package import *


class Alps(CMakePackage):
    """
    The ALPS project (Algorithms and Libraries for Physics Simulations) aims at providing generic
    parallel algorithms for classical and quantum lattice models and provides utility classes and
    algorithm for many others.
    """

    homepage = "https://alps.comp-phys.org"
    url = "https://github.com/ALPSim/ALPS/archive/refs/tags/v3.1.0.tar.gz"
    git = "https://github.com/ALPSim/ALPS.git"

    maintainers("Ooolab", "egull", "Sinan81")

    # v2.3.3's LICENSE.txt is already the MIT license
    license("MIT", checked_by="egull")

    version("master", branch="master")
    version("3.1.0", sha256="28075c2cab592aee336f87c36353e62f36a71584c70ce28d6c30b0d6dcff7ed2")
    # Releases before 3.1 are no longer maintained upstream
    version(
        "3.0.0",
        sha256="ea44545afc570de7df8c01f093b769adf344f72579968b700e4e93df9eedb0ea",
        deprecated=True,
    )
    version(
        "2.3.4-beta.2",
        sha256="ca2e1307630e6fccac279ab7711036f7c6dee43c386fd6f24cfc77c86a3c7f1c",
        deprecated=True,
    )
    version(
        "2.3.3",
        sha256="73d8c9038d00c7f768f65474b2a657d5c49daf105ddfcaef7d16737500b5d02f",
        deprecated=True,
    )

    variant("mpi", default=True, description="Build with MPI support")
    variant(
        "python",
        default=True,
        when="@3.1:",
        description="Build and install the pyalps Python package",
    )
    variant("openmp", default=False, when="@3.1:", description="Build with OpenMP support")
    variant(
        "nfft",
        default=True,
        when="@3.1:",
        description="Use NFFT3 for CT-HYB-SEGMENT frequency measurements",
    )

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    # No Fortran: 3.1 builds only C and C++, older releases leave ALPS_BUILD_FORTRAN off

    depends_on("cmake@3.18:", type="build")
    depends_on("cmake@3.22:", type="build", when="@3:")
    depends_on("cmake@3.27:", type="build", when="@3.1:")

    # --- Boost, three schemes ---
    # @3.1: (and @master, by Spack's infinity-version ordering) only uses
    # Boost headers and finds Boost through its CMake config package; no
    # compiled Boost library is linked. Not build-only: the installed ALPS
    # headers include Boost, the exported targets carry Boost::headers and
    # ALPSConfig.cmake calls find_dependency(Boost), so projects built
    # against ALPS need it too.
    depends_on("boost@1.76:", when="@3.1:")

    # @3.0 consumes an externally built (Spack) Boost via ALPS_USE_SYSTEM_BOOST.
    # Compiled Boost with all required library components.
    # Minimum 1.69: boost::system became header-only in 1.69; ALPS_USE_SYSTEM_BOOST
    # omits it from the explicit link list, which is only valid for Boost >= 1.69.
    depends_on(
        "boost@1.69:"
        "+filesystem+serialization+system+program_options"
        "+regex+thread+date_time+chrono+timer+iostreams+test+python",
        type=("build", "link"),
        when="@3.0",
    )
    depends_on("boost+mpi", when="@3.0 +mpi")
    depends_on("boost~mpi", when="@3.0 ~mpi")
    # Boost >= 1.87 supports NumPy 2. Older Boost can auto-detect NumPy and
    # compile its incompatible NumPy module even when boost~numpy is requested.
    requires("^boost@1.87:", when="@3.0 ^py-numpy@2:")
    requires("^boost+numpy", when="@3.0 ^boost@1.87:")
    requires("^boost+numpy", when="@3.0 ^boost@1.69:1.86 ^py-numpy@:1")

    # Legacy 2.x releases compile Boost from a source tree staged as a resource;
    # this dependency only selects which source tarball resource is staged
    # (see the resource table below). Upper bound must match the last entry
    # in that table.
    depends_on("boost@1.80:1.90", type="build", when="@:2.3.4")

    # @3.1: only needs FFTW with NFFT, but then links it directly: ALPS's
    # FindNFFT3.cmake adds libfftw3 to the CT-HYB-SEGMENT link line itself
    depends_on("fftw", when="@:3.0")
    depends_on("fftw", when="+nfft")
    depends_on("nfft", when="+nfft")
    # fftw defaults to +mpi; keep MPI out of ~mpi builds altogether
    depends_on("fftw~mpi", when="@:3.0 ~mpi")
    depends_on("fftw~mpi", when="+nfft ~mpi")
    depends_on("blas")
    depends_on("lapack")
    depends_on("mpi", when="+mpi")
    depends_on("llvm-openmp", when="+openmp %apple-clang")
    # Serial HDF5 for all versions, with and without MPI: ALPS does no parallel
    # HDF5 I/O, and 3.1 ~mpi refuses to configure with a parallel HDF5
    depends_on("hdf5~mpi")
    depends_on("hdf5+hl", when="@:3.0")
    depends_on("hdf5@1.10.5:", when="@3.1:")
    depends_on("zlib-api", when="@:3.0")

    # @3.1: the applications (MaxEnt) and the ALPS::aleav2 and ALPS::gf
    # components need Eigen
    depends_on("eigen@3.3:", when="@3.1:")
    # Found as an installed package first; otherwise ALPS downloads it at
    # configure time
    depends_on("googletest@1.14:", type="test", when="@3.1:")
    # The application tests run Python scripts; the MaxEnt reference tests
    # read HDF5 files with NumPy and h5py
    depends_on("python@3.10:", type="test", when="@3.1:")
    depends_on("py-numpy", type="test", when="@3.1:")
    depends_on("py-h5py", type="test", when="@3.1:")

    # @3.1: only supports LP64 BLAS/LAPACK with lowercase, trailing-underscore
    # symbols
    conflicts("^openblas+ilp64", when="@3.1:")
    conflicts("^intel-oneapi-mkl+ilp64", when="@3.1:")
    requires("^openblas symbol_suffix=none", when="@3.1: ^openblas")

    # Up to 3.0 the Python bindings are built by ALPS's own CMake project.
    depends_on("python@3.9:", type=("build", "link", "run"), when="@:3.0")
    depends_on("py-numpy", type=("build", "run"), when="@:3.0")
    depends_on("py-scipy", type=("build", "run"), when="@:3.0")
    depends_on("py-matplotlib", type=("build", "run"), when="@:3.0")
    extends("python", when="@:3.0")

    # From 3.1 on the SDK itself only installs the alps-xml script, which
    # runs xsltproc.
    depends_on("python@3:", type="run", when="@3.1:")
    depends_on("libxslt", type="run", when="@3.1:")

    # From 3.1 on pyalps is a separate scikit-build-core project in
    # python/pyalps, built against the installed SDK of exactly the same
    # version. It is installed into the same prefix after the SDK, so that
    # "spack install alps" keeps providing the Python package and the two
    # cannot differ in version.
    with when("@3.1: +python"):
        extends("python")
        # GCC's -flto=auto (nanobind's default) runs make, which must read
        # the FIFO jobserver Spack exports (GNU make 4.4+)
        depends_on("gmake@4.4:", type="build")
        depends_on("python@3.10:", type=("build", "link", "run"))
        depends_on("py-pip", type="build")
        depends_on("py-scikit-build-core@1:", type="build")
        # Pinned exactly upstream: downstream extensions share nanobind's internals ABI
        depends_on("py-nanobind@2.15.0", type="build")
        depends_on("py-numpy@1.26:", type=("build", "run"))
        depends_on("py-scipy@1.13:", type=("build", "run"))
        depends_on("py-matplotlib@3.8:", type=("build", "run"))
        depends_on("py-lxml@5:", type=("build", "run"))

    # Boost source tree for legacy 2.x releases, which build Boost themselves.
    # See https://github.com/ALPSim/ALPS/issues/6#issuecomment-2604912169
    # for why this is needed
    for boost_version, boost_checksum in (
        # boost version, shasum
        ("1.90.0", "49551aff3b22cbc5c5a9ed3dbc92f0e23ea50a0f7325b0d198b705e8ee3fc305"),
        ("1.89.0", "85a33fa22621b4f314f8e85e1a5e2a9363d22e4f4992925d4bb3bc631b5a0c7a"),
        ("1.88.0", "46d9d2c06637b219270877c9e16155cbd015b6dc84349af064c088e9b5b12f7b"),
        ("1.87.0", "af57be25cb4c4f4b413ed692fe378affb4352ea50fbe294a11ef548f4d527d89"),
        ("1.86.0", "1bed88e40401b2cb7a1f76d4bab499e352fa4d0c5f31c0dbae64e24d34d7513b"),
        ("1.85.0", "7009fe1faa1697476bdc7027703a2badb84e849b7b0baad5086b087b971f8617"),
        ("1.84.0", "cc4b893acf645c9d4b698e9a0f08ca8846aa5d6c68275c14c3e7949c24109454"),
        ("1.83.0", "6478edfe2f3305127cffe8caf73ea0176c53769f4bf1585be237eb30798c3b8e"),
        ("1.82.0", "a6e1ab9b0860e6a2881dd7b21fe9f737a095e5f33a3a874afc6a345228597ee6"),
        ("1.81.0", "71feeed900fbccca04a3b4f2f84a7c217186f28a940ed8b7ed4725986baf99fa"),
        ("1.80.0", "1e19565d82e43bc59209a168f5ac899d3ba471d55c7610c677d4ccf2c9c500c0"),
    ):
        resource(
            when="@:2.3.4 ^boost@{0}".format(boost_version),
            name="boost_source_files",
            url="https://downloads.sourceforge.net/project/boost/boost/{0}/boost_{1}.tar.bz2".format(
                boost_version, boost_version.replace(".", "_")
            ),
            sha256=boost_checksum,
            destination="",
            placement="boost_source_files",
        )

    # Patch for >=Boost 1.88.0 compatibility (legacy 2.x releases only; the
    # 3.x sources already carry these fixes)
    def patch(self):
        if self.spec.satisfies("@3:"):
            return

        # Only apply patch for Boost versions greater than 1.87
        # Check if boost dependency is specified and get its version
        if "boost" not in self.spec:
            return

        boost_spec = self.spec["boost"]
        # Compare versions: only apply patch if boost version > 1.87
        if boost_spec.version > Version("1.87"):
            # Fix boost::is_same and boost::add_const for >=Boost 1.88.0 compatibility
            # These type traits were moved to std:: in >=Boost 1.88.0

            # First, let's add necessary includes
            filter_file(
                "#include <boost/type_traits.hpp>",
                "#include <boost/type_traits.hpp>\n#include <type_traits>",
                "src/alps/numeric/matrix/strided_iterator.hpp",
            )

            filter_file(
                "#include <boost/type_traits.hpp>",
                "#include <boost/type_traits.hpp>\n#include <type_traits>",
                "src/alps/numeric/matrix/matrix_element_iterator.hpp",
            )

            # Now replace boost::is_same with std::is_same
            filter_file(
                "boost::is_same", "std::is_same", "src/alps/numeric/matrix/strided_iterator.hpp"
            )

            filter_file(
                "boost::is_same",
                "std::is_same",
                "src/alps/numeric/matrix/matrix_element_iterator.hpp",
            )

            # Replace boost::add_const with std::add_const
            filter_file(
                "boost::add_const",
                "std::add_const",
                "src/alps/numeric/matrix/strided_iterator.hpp",
            )

            filter_file(
                "boost::add_const",
                "std::add_const",
                "src/alps/numeric/matrix/matrix_element_iterator.hpp",
            )

    def _bla_vendor(self):
        """CMake BLA_VENDOR for the concretized BLAS/LAPACK, or None.

        ALPS 3.1 finds BLAS/LAPACK with CMake's FindBLAS/FindLAPACK and
        records the vendor in ALPSConfig.cmake for projects that use the SDK.
        """
        blas = self.spec["blas"]
        if self.spec["lapack"].name != blas.name:
            return None
        if blas.name == "openblas":
            return "OpenBLAS"
        if blas.name == "intel-oneapi-mkl":
            return "Intel10_64lp_seq" if blas.satisfies("threads=none") else "Intel10_64lp"
        if blas.name == "netlib-lapack":
            return "Generic"
        if blas.name == "apple-accelerate":
            return "Apple"
        return None

    def cmake_args(self):
        if self.spec.satisfies("@3.1:"):
            return self._cmake_args_sdk()
        return self._cmake_args_legacy()

    def _dependency_args(self):
        """Dependencies that the pyalps build looks up again through
        ALPSConfig.cmake: both builds get the concretized libraries.
        """
        args = [
            # Only matter for "spack install --dirty": a BOOST_ROOT or HDF5_ROOT
            # left in the user's environment (modules, conda) would otherwise win
            self.define("Boost_ROOT", self.spec["boost"].prefix),
            self.define("HDF5_ROOT", self.spec["hdf5"].prefix),
            # FindBLAS/FindLAPACK use these as given. Without them, a provider
            # that _bla_vendor does not know lets CMake pick up a host library
            # (Accelerate on macOS, MKLROOT) instead of the Spack-built one.
            self.define("BLAS_LIBRARIES", self.spec["blas"].libs.joined(";")),
            self.define("LAPACK_LIBRARIES", self.spec["lapack"].libs.joined(";")),
        ]
        vendor = self._bla_vendor()
        if vendor:
            args.append(self.define("BLA_VENDOR", vendor))
        return args

    def _cmake_args_sdk(self):
        """ALPS 3.1 and later: the CMake SDK build."""
        args = [
            self.define_from_variant("ALPS_ENABLE_MPI", "mpi"),
            self.define_from_variant("ALPS_ENABLE_OPENMP", "openmp"),
            self.define_from_variant("ALPS_ENABLE_NFFT", "nfft"),
            self.define("ALPS_BUILD_TESTING", self.run_tests),
            # Optional tools that are only built when these happen to be
            # found: keep the build independent of the host
            self.define("CMAKE_DISABLE_FIND_PACKAGE_GSL", True),
            self.define("CMAKE_DISABLE_FIND_PACKAGE_SQLite3", True),
        ]
        args += self._dependency_args()

        return args

    @run_after("install", when="+python")
    def install_pyalps(self):
        # pyproject.toml maps this to the ALPS CMake package directory
        os.environ["ALPS_DIR"] = join_path(self.prefix.share, "alps")
        # The applications are already in prefix.bin; don't copy them, and
        # their entry points, into the Python package as well
        os.environ["PYALPS_BUNDLE_APPLICATIONS"] = "OFF"
        os.environ["CMAKE_ARGS"] = " ".join(self._dependency_args())
        with working_dir(join_path(self.stage.source_path, "python", "pyalps")):
            pip(*PythonPipBuilder.std_args(), f"--prefix={self.prefix}", ".")

    def _cmake_args_legacy(self):
        """ALPS 3.0 and the 2.x releases."""
        args = [
            # ALPS's cache variable is ALPS_ENABLE_MPI and defaults to ON,
            # so it must be set OFF explicitly for ~mpi
            self.define_from_variant("ALPS_ENABLE_MPI", "mpi"),
            # Explicit rather than relying on the double-negative
            # NOT_ALPS_BUILD_PYTHON default in ALPS's CMakeLists
            self.define("ALPS_BUILD_PYTHON", True),
            self.define("CMAKE_INSTALL_RPATH_USE_LINK_PATH", True),
            self.define("CMAKE_BUILD_WITH_INSTALL_RPATH", True),
            self.define("HDF5_DIR", self.spec["hdf5"].prefix),
            # HDF5 supplies its own compression dependencies. ALPS does not
            # call SZIP directly, and probing it can add unrelated host headers.
            self.define("CMAKE_DISABLE_FIND_PACKAGE_SZIP", True),
            # Hand the concretized BLAS/LAPACK to ALPS explicitly.  Its
            # FindLapack.cmake otherwise probes the host first (MKLROOT in the
            # environment, Accelerate on macOS) and links whatever it finds
            # there instead of the Spack-built provider.
            self.define("BLAS_LIBRARY", self.spec["blas"].libs.joined(";")),
            self.define("LAPACK_LIBRARY", self.spec["lapack"].libs.joined(";")),
        ]

        if self.spec.satisfies("+mpi"):
            args += [
                self.define("MPI_CXX_COMPILER", self.spec["mpi"].mpicxx),
                self.define("MPI_C_COMPILER", self.spec["mpi"].mpicc),
            ]

        if self.spec.satisfies("@3.0"):
            # Consume the Spack-built Boost directly
            args += [
                self.define("ALPS_USE_SYSTEM_BOOST", True),
                self.define("BOOST_ROOT", self.spec["boost"].prefix),
                self.define("Boost_USE_STATIC_LIBS", self.spec["boost"].satisfies("~shared")),
            ]
        else:
            # Legacy 2.x releases build Boost from the staged source tree.
            # Platform-specific C++ flags: -stdlib=libc++ defeats ALPS's
            # obsolete clang logic that would otherwise force libstdc++
            cstdlibstr = ""
            if self.spec.satisfies("platform=darwin"):
                cstdlibstr = " -stdlib=libc++"

            cxx_flags = (
                self.compiler.cxx14_flag
                + " -fpermissive -DBOOST_NO_AUTO_PTR -DBOOST_FILESYSTEM_NO_CXX20_ATOMIC_REF"
                + " -DBOOST_TIMER_ENABLE_DEPRECATED"
                + cstdlibstr
            )

            args += [
                self.define("CMAKE_CXX_FLAGS", cxx_flags),
                self.define(
                    "Boost_SRC_DIR", os.path.join(self.stage.source_path, "boost_source_files")
                ),
                self.define("Boost_USE_STATIC_LIBS", True),
                self.define("Boost_USE_STATIC_RUNTIME", False),
            ]

        return args

    def setup_build_environment(self, env):
        if self.spec.satisfies("@3.1:"):
            # The SDK build takes everything it needs from cmake_args
            return

        # Python headers for ALPS C extension compilation
        env.append_path("CPLUS_INCLUDE_PATH", self.spec["python"].headers.directories[0])

        # For MPI - set compiler wrappers
        if "+mpi" in self.spec:
            env.set("MPI_CXX", self.spec["mpi"].mpicxx)
            env.set("MPI_CC", self.spec["mpi"].mpicc)
            env.set("MPICXX", self.spec["mpi"].mpicxx)
            if hasattr(self.spec["mpi"], "headers"):
                env.append_path("CPLUS_INCLUDE_PATH", self.spec["mpi"].headers.directories[0])

        if self.spec.satisfies("@3.0"):
            # BOOST_ROOT as env var for FindBoost module-mode detection
            env.set("BOOST_ROOT", self.spec["boost"].prefix)
        else:
            # Set up environment for boost source compilation
            boost_src_dir = os.path.join(self.stage.source_path, "boost_source_files")
            env.set("BOOST_ROOT", boost_src_dir)
            env.set("Boost_SRC_DIR", boost_src_dir)

            # For Python
            env.set("PYTHON", self.spec["python"].command.path)
