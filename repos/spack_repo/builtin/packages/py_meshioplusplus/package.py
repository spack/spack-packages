# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyMeshioplusplus(PythonPackage):
    """meshio++: I/O for many mesh formats. A C++20 core (pybind11) with a
    pure-Python fallback for every format, so behavior and file compatibility
    are identical whether or not the native libraries are present."""

    homepage = "https://github.com/loumalouomega/meshioplusplus"
    # 6.0.0 has no PyPI sdist, so build every version from the GitHub archive
    # (scikit-build-core builds fine from the source tree) for a uniform source.
    url = "https://github.com/loumalouomega/meshioplusplus/archive/refs/tags/v23.1.1.tar.gz"
    git = "https://github.com/loumalouomega/meshioplusplus.git"

    maintainers("loumalouomega")

    license("MIT", checked_by="loumalouomega")

    # Upstream's default branch moved from main to master at v7.0.0.
    version("master", branch="master")
    version("23.1.1", sha256="3eac49093d4ffe7221d68d7f92d30378fffd7ba0a622db911a76f60d7e4d5ea9")
    version("22.0.0", sha256="b14a71364843d423642b860c3c72b4fc862246881ab0bbbc4af2adb17bfdbf64")
    version("21.3.0", sha256="a1f5387cbd72320f7c0f7973e02dd046b0627ccf9001411a81a7bad90fb7739e")
    version("20.1.1", sha256="c7c49fed5e9ef33188775ad8a78a40c9a79e5449a7bb23db7a954ab88b81e863")
    version("19.0.0", sha256="aef52dbad3d0945f8ba55c856602787a9594a520fd84cc067de36726eca2e808")
    version("18.3.0", sha256="dfb9a052418f009244d7bbe2d0ff6590f42453ccd90a39f5e0b4d1020f6b3a06")
    version("17.23.0", sha256="a9cf639346a3ea4ff16156f4c376c0735ee2c594aedb13cebec7b6fdec8e0d9e")
    version("9.10.0", sha256="6006148e1afb57f6d9426209775c2c6b008d8e10bd3d80ff7c676af9a99fd5fa")
    version("9.4.1", sha256="dc57060303b90a18128e259c5266d48d4a80e68d535ac028467b3ac8d518d772")
    version("9.0.0", sha256="8d7fdab4763a2174291e40c5da503bbb6d37b36591a54f7c0b1fa869eef54798")
    version("8.7.0", sha256="d8721aa4ed82ef2f7fe49062910826a7012f6823eb22d5290690c298eafe68ec")
    # v8.0.0: the WebAssembly build gained every core format; no change to the
    # Python wheel this package builds.
    version("8.0.0", sha256="ba0434950e9e2ef165ff9d50043ee6bb3e4359e7bc72ba77108553b7aad4b83f")
    version("7.0.0", sha256="797809b8c645d4712de9160ea375b0dc301b593844c475ca5bdbeb6490446c9a")
    version("6.6.1", sha256="327c1b146fefa3eb19404e2b422b5cf789fe81b8f402fea9694124d50b13e88b")
    version("6.6.0", sha256="a585a7b932a9a893b17710f68ed64a04b492d12abfe74c5744812fb44599cbae")
    version("6.5.0", sha256="f0ebdb7a547097ae338b2295eaa2cb08fe728a7d32c408f4109511ded3196779")
    version("6.4.0", sha256="d969bb081ac5bb9b43ce0fa32d3c6a5a8fc53a9f4ad086b03d7ebb40368a01fb")
    version("6.3.0", sha256="ead9fd2264ba809903c91347b7cbd1e526ac78373b2935590c967cad20aacf59")
    version("6.2.0", sha256="275c1a938845a416040b1517fb8f9c1c008e86ad888b432d0852eba0fac83126")
    version("6.1.0", sha256="0061d9b3ff20b65f6bb66dc4787b4c8f5c9f3abc9567b0b9e60fab28a8774afa")
    version("6.0.0", sha256="c5edd1c3f961a6282f08a76205e060ed3cb985401381313beb02788bc537ba94")

    variant("hdf5", default=True, description="C++ HDF5-backed formats and the h5py fallback")
    variant(
        "netcdf",
        default=True,
        description="C++ netCDF-backed format (Exodus) and the netCDF4 fallback",
    )
    variant("zlib", default=True, description="C++ VTU zlib compression path")
    variant(
        "zstd",
        default=False,
        description="C++ VTK XML zstd compression codec and the zstandard fallback",
        when="@7.3:",
    )
    variant(
        "lz4",
        default=False,
        description="C++ VTK XML lz4 compression codec and the lz4 fallback",
        when="@7.3:",
    )
    variant(
        "kahip", default=False, description="KaHIP-backed mesh partitioning quality", when="@7.6:"
    )

    variant(
        "bzip2", default=False, description="C++ native bzip2 path for libMesh", when="@16.12:"
    )
    variant("lzma", default=False, description="C++ VTK XML lzma compression codec", when="@17.3:")
    variant(
        "occt",
        default=False,
        description="OpenCASCADE-backed fit_cad operation and STEP/IGES reading",
        when="@16.41:",
    )
    variant(
        "cgnslib",
        default=False,
        description="Official CGNS library for ADF containers",
        when="@9.22:",
    )
    variant("adios2", default=False, description="Native DOLFINx VTX (.bp) reader", when="@16.13:")
    variant(
        "tecio", default=False, description="TecIO .szplt reader (manual download)", when="@16.13:"
    )

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("cmake@3.15:", type="build")
    # +pyproject: py-scikit-build-core@:0.8 only pulls in py-pyproject-metadata
    # / py-pathspec (needed to parse our PEP 621 pyproject.toml) when this
    # variant is set; without it, the concretizer can pick @0.8~pyproject and
    # the build fails at "Preparing metadata (pyproject.toml)".
    depends_on("py-scikit-build-core@0.8: +pyproject", type="build", when="@:17.10")
    # pyproject.toml's minimum-version moved to 0.11 at v17.11.0, when the
    # PEP 639 licence metadata landed; older backends refuse to build it.
    depends_on("py-scikit-build-core@0.11:", type="build", when="@17.11:")
    depends_on("py-pybind11@2.11:", type="build")
    depends_on("py-pybind11@2.13:", type="build", when="@21:")

    depends_on("python@3.8:", type=("build", "link", "run"), when="@:17")
    # v18.0.0 dropped Python 3.8 and 3.9.
    depends_on("python@3.10:", type=("build", "link", "run"), when="@18:")
    depends_on("py-numpy@1.20:", type=("build", "run"))
    depends_on("py-rich", type="run")

    depends_on("hdf5", when="+hdf5")
    # Some HDF5 formats (e.g. MED) always run the Python implementation.
    depends_on("py-h5py", when="+hdf5", type="run")
    depends_on("netcdf-c", when="+netcdf")
    depends_on("py-netcdf4", when="+netcdf", type="run")
    depends_on("zlib-api", when="+zlib")
    depends_on("zstd", when="+zstd")
    depends_on("py-zstandard", when="+zstd", type="run")
    depends_on("lz4", when="+lz4")
    depends_on("bzip2", when="+bzip2")
    depends_on("xz", when="+lzma")
    depends_on("opencascade@7.6:", when="+occt")
    depends_on("hdf5", when="+cgnslib")
    depends_on("cgns~mpi", when="+cgnslib")
    depends_on("adios2~mpi", when="+adios2")
    depends_on("tecio~mpi", when="+tecio")
    depends_on("py-lz4", when="+lz4", type="run")
    # KaHIP has no PyPI/Spack Python fallback package; +kahip only wires up
    # the native accelerator.
    depends_on("kahip", when="+kahip")

    # meshio++ requires a C++20 toolchain for the native core.
    conflicts("%gcc@:9", msg="meshio++ needs GCC >= 10 for C++20")
    conflicts("+cgnslib", when="~hdf5", msg="The CGNS library backend requires +hdf5")

    def config_settings(self, spec, prefix):
        # scikit-build-core forwards these to the CMake configure. The pybind11
        # extension requires the MESHIO mesh backend, which is the CMake default.
        def onoff(variant):
            return "ON" if spec.satisfies(variant) else "OFF"

        settings = {
            # hdf5's shared library reaches the link line only through
            # find_package(HDF5)'s imported target, so the directory CMake
            # resolved it from never makes it into Spack's seeded install
            # RPATH: the built _core extension has a DT_NEEDED on
            # libhdf5.so.<abi> with no RPATH entry for it. `spack load` does not
            # paper over the gap either -- for this spec it exports
            # CMAKE_PREFIX_PATH, PATH and PKG_CONFIG_PATH but no
            # LD_LIBRARY_PATH -- so `import meshioplusplus` fails with
            # "ImportError: libhdf5.so.310: cannot open shared object file" on
            # an otherwise correct +hdf5 build. use-link-path makes CMake add
            # the directory of every external library it actually linked, which
            # is where hdf5's was coming from. Verified by readelf on the
            # installed extension plus a real import. meshioplusplus itself
            # needs no equivalent: its libmeshioplusplus.so.0 already resolves
            # hdf5 without it.
            "cmake.define.CMAKE_INSTALL_RPATH_USE_LINK_PATH": "ON",
            "cmake.define.MESHIOPLUSPLUS_WITH_HDF5": onoff("+hdf5"),
            "cmake.define.MESHIOPLUSPLUS_WITH_NETCDF": onoff("+netcdf"),
            "cmake.define.MESHIOPLUSPLUS_WITH_ZLIB": onoff("+zlib"),
            "cmake.define.MESHIOPLUSPLUS_WITH_ZSTD": onoff("+zstd"),
            "cmake.define.MESHIOPLUSPLUS_WITH_LZ4": onoff("+lz4"),
            "cmake.define.MESHIOPLUSPLUS_WITH_KAHIP": onoff("+kahip"),
        }
        if spec.satisfies("@9.22:"):
            settings["cmake.define.MESHIOPLUSPLUS_WITH_CGNSLIB"] = onoff("+cgnslib")
        if spec.satisfies("@16.12:"):
            settings["cmake.define.MESHIOPLUSPLUS_WITH_BZIP2"] = onoff("+bzip2")
        if spec.satisfies("@16.13:"):
            settings["cmake.define.MESHIOPLUSPLUS_WITH_ADIOS2"] = onoff("+adios2")
            settings["cmake.define.MESHIOPLUSPLUS_WITH_TECIO"] = onoff("+tecio")
            if spec.satisfies("+tecio"):
                settings["cmake.define.TECIO_ROOT"] = str(spec["tecio"].prefix)
        if spec.satisfies("@16.41:"):
            settings["cmake.define.MESHIOPLUSPLUS_WITH_OCCT"] = onoff("+occt")
        if spec.satisfies("@17.3:"):
            settings["cmake.define.MESHIOPLUSPLUS_WITH_LZMA"] = onoff("+lzma")
        return settings
