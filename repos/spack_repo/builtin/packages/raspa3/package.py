# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage, generator

from spack.package import *


class Raspa3(CMakePackage):
    """RASPA3 is a modern Monte Carlo and Molecular Dynamics simulation package
    for adsorption and diffusion in porous materials."""

    homepage = "https://iraspa.github.io/RASPA3/"
    url = "https://github.com/iRASPA/RASPA3/archive/refs/tags/v3.1.0.tar.gz"
    git = "https://github.com/iRASPA/RASPA3.git"

    maintainers("CISSSCO")

    license("MIT", checked_by="CISSSCO")

    version("3.1.0", sha256="5e201c45b04497e709a6941af26b83a09e581b29a150e8b00b441d1081956647")

    generator("ninja")

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("cmake@4.3.0:", type="build")

    # C++26 and `import std;` require GCC 15+ or Clang 18.1.2+
    conflicts("%gcc@:14", msg="RASPA3 requires GCC 15 or newer for C++26 and import std support")
    conflicts(
        "%llvm@:18.1.1",
        msg="RASPA3 requires LLVM/Clang 18.1.2 or newer for import std support",
    )
    conflicts(
        "%apple-clang@:16",
        msg="RASPA3 requires a newer compiler for C++26 and import std support",
    )

    depends_on("blas")
    depends_on("lapack")
    depends_on("fftw@3:")
    depends_on("hdf5@1.12:+cxx+hl")
    depends_on("opencl-c-headers@2022.01.04:")
    depends_on("opencl-icd-loader@2022.01.04:")
    depends_on("zlib-api")
    depends_on("googletest@1.17:", type="test")

    patch("use-system-deps.patch", when="@3.1.0")

    def flag_handler(self, name, flags):
        if name == "cxxflags":
            lapack = self.spec["lapack"]
            if "ilp64" in lapack.variants and lapack.satisfies("+ilp64"):
                flags.append("-DBLAS_ILP64")
        return (flags, None, None)

    def cmake_args(self):
        spec = self.spec
        fftw = spec["fftw"]
        fftw3_threads = find_libraries(
            "libfftw3_threads", fftw.prefix, shared=fftw.satisfies("+shared"), recursive=True
        )
        lapack = spec["lapack"]
        ilp64 = "ilp64" in lapack.variants and lapack.satisfies("+ilp64")

        args = [
            # Avoid hardcoded static libc++ or Homebrew LLVM library paths in favor of
            # standard Spack-linked prefix dependencies.
            self.define("CONDA", True),
            self.define("RASPA_USE_SYSTEM_HDF5", True),
            self.define("RASPA_USE_SYSTEM_GTEST", True),
            self.define("BUILD_APP", True),
            self.define("BUILD_PYTHON", False),
            self.define("BUILD_DOXYGEN", False),
            self.define("BUILD_BENCHMARKS", False),
            self.define("BUILD_LIBTORCH", False),
            self.define("BUILD_TESTING", self.run_tests),
            self.define("FETCHCONTENT_FULLY_DISCONNECTED", True),
            self.define("BLAS_LIBRARIES", spec["blas"].libs.joined(";")),
            self.define("LAPACK_LIBRARIES", lapack.libs.joined(";")),
            self.define("BLA_SIZEOF_INTEGER", 8 if ilp64 else 4),
            self.define("FFTW3_INCLUDE_DIR", fftw.prefix.include),
            self.define("FFTW3_LIBRARY", fftw.libs[0]),
            self.define("FFTW3_THREADS_LIBRARY", fftw3_threads[0]),
        ]

        if self.run_tests:
            args.extend(
                [
                    self.define("BUILD_TESTING_MATHKIT", True),
                    self.define("BUILD_TESTING_FOUNDATIONKIT", True),
                    self.define("BUILD_TESTING_SYMMETRYKIT", True),
                    self.define("BUILD_TESTING_STRUCTUREKIT", True),
                    self.define("BUILD_TESTING_RASPAKIT", True),
                    self.define("BUILD_TESTING_RASPA3", True),
                ]
            )

        return args

    def setup_run_environment(self, env: EnvironmentModifications) -> None:
        env.set("RASPA_DIR", self.prefix)

    def test_raspa3_help(self):
        """Run raspa3 --help to verify installation."""
        raspa3 = which(self.prefix.bin.raspa3, required=True)
        out = raspa3("--help", output=str, error=str)
        assert "raspa3" in out
