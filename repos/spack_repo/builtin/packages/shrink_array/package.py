# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


def _valid_chunk_size(x):
    """What the library accepts (is_valid_chunk_size): a power of two or a multiple of 64."""
    return x.isdigit() and int(x) > 0 and (int(x) % 64 == 0 or int(x) & (int(x) - 1) == 0)


class ShrinkArray(CMakePackage):
    """Compressed arrays for C++ HPC codes: used like a std::vector, they take
    less memory when large parts of them hold the same value -- zero, or a few
    repeated values. An array is cut into chunks of S elements; a uniform chunk
    keeps no buffer of its own. Arrays of 10^9 elements, written from OpenMP
    threads -- or, with threads=std, from std::threads or TBB.

    Installs one library per variant and chunk size, found with
    find_package(shrink_array): shrink_array::zero_<S>, shrink_array::zero_or_value_<S>,
    shrink_array::zero_any_<S> (static S), shrink_array::<variant>_dyn (runtime S),
    shrink_array::<variant> (the first static size). The names of the versions
    before 0.3.0, find_package(chunk) and chunk::chunk_<variant>_<S>, are still
    provided, deprecated."""

    homepage = "https://github.com/cea-hpc/shrink-array"
    url = "https://github.com/cea-hpc/shrink-array/archive/refs/tags/v0.5.0.tar.gz"
    git = "https://github.com/cea-hpc/shrink-array.git"

    maintainers("phil12692")

    license("Apache-2.0")

    version("develop", branch="develop")
    version("0.5.0", sha256="cdbc116c7788ac29c5209644493b366458c176a3f7e8c738d9623db1f482c106")
    version("0.4.1", sha256="c2131ce3a1748abef14fc27f8a5ff97932963e1d654be2f1f0b428e39ba1359d")
    version("0.4.0", sha256="3706af7f59e0f9886abacd1896cd1afe0e2a4d3ab1509cc1d5c1111e6a9c306a")
    version("0.3.0", sha256="88e69660515b27a9627c4facea67cddfa4534baa27c396f8ee74602648d69e85")

    variant(
        "threads",
        default="openmp",
        values=("openmp", "std", "serial"),
        multi=False,
        description="Threading backend of the libraries (CHUNK_THREADS): openmp; std, "
        "std::jthread workers of the library's own, for programs whose threads are "
        "std::threads or TBB; serial",
    )
    variant(
        "tbb",
        default=False,
        description="With +examples and threads=std: also the TBB bench and the TBB adaptor's "
        "validation (CHUNK_WITH_TBB). The libraries never link TBB: a TBB program includes "
        "chunk/tbb_adaptor.h and links TBB itself",
    )
    variant(
        "sizes",
        default="256,1024",
        values=_valid_chunk_size,
        multi=True,
        description="Static chunk sizes, each a power of two or a multiple of 64: one library "
        "per variant and size (shrink_array::zero_any_256, ...); "
        "the smallest is the one of the bare shrink_array::<variant> targets",
    )
    variant(
        "dyn",
        default=True,
        description="Also a runtime-size library per variant (shrink_array::<variant>_dyn): "
        "adaptive re-chunk",
    )
    variant(
        "fast_alloc",
        default=True,
        description="The fast_allocators slab allocator for the chunk buffers "
        "(off: the standard allocator)",
    )
    variant("stats", default=False, description="Collect compression statistics (CHUNK_STATS)")
    variant(
        "second_value_indexed",
        default=False,
        description="zero_any: second values as 4-byte identifiers "
        "(less memory, about +3% write time)",
    )
    variant(
        "checks",
        default=False,
        description="Runtime invariant checks in an optimised build (CHUNK_CHECK_OPTIM)",
    )
    variant(
        "examples",
        default=False,
        description="Also build the examples, benchmarks and validation harnesses (not installed)",
    )

    depends_on("cxx", type="build")
    # C: the reduced models of formal/, built with the tests only.
    depends_on("c", type="build")
    depends_on("cmake@3.20:", type="build")
    depends_on("tbb", when="+tbb")
    # shrink_bench compresses its reference data (find_package(BZip2 REQUIRED));
    # from 0.4.1, with libzstd, much faster (SHRINK_BENCH_ZSTD, found when present).
    depends_on("bzip2", when="+examples")
    depends_on("zstd", when="@0.4.1: +examples")
    # The source checks registered as tests (scripts/check_*.py) and the scripts
    # the validation runs (str.removesuffix in scripts/check_docs.py).
    depends_on("python@3.9:", type="test")
    # threads=openmp: the OpenMP runtime is the compiler's own (libgomp, libomp,
    # libiomp5), found by find_package(OpenMP). No package to depend on: a
    # Clang without libomp fails at configure, with CMake's message.

    # Linux only: membarrier, madvise, mincore, /proc.
    requires("platform=linux", msg="shrink-array relies on Linux system calls and /proc")

    # C++20 (GCC 13 and Clang 18 are the oldest tested).
    conflicts("%gcc@:12", msg="shrink-array needs GCC 13 or later")
    conflicts("%clang@:17", msg="shrink-array needs Clang 18 or later")
    conflicts("+tbb", when="~examples", msg="+tbb builds TBB examples only: add +examples")
    conflicts("+tbb", when="threads=openmp", msg="the TBB examples need threads=std")
    conflicts("+tbb", when="threads=serial", msg="the TBB examples need threads=std")

    def cmake_args(self):
        spec = self.spec
        # Spack 1.0 hands over the default of a variant checked by a function as
        # one value, "256,1024".
        sizes = sorted(",".join(spec.variants["sizes"].value).split(","), key=int)
        threads = spec.variants["threads"].value
        args = [
            # CHUNK_OPENMP for every backend; CHUNK_THREADS (which sets it to
            # match) for the std one, below.
            self.define("CHUNK_OPENMP", threads == "openmp"),
            self.define("CHUNK_STATIC_SIZES", ";".join(sizes)),
            self.define("CHUNK_DEFAULT_SIZE", sizes[0]),
            self.define_from_variant("CHUNK_BUILD_DYN", "dyn"),
            self.define("CHUNK_STD_ALLOC", spec.satisfies("~fast_alloc")),
            self.define_from_variant("CHUNK_STATS", "stats"),
            self.define_from_variant("CHUNK_SECOND_VALUE_INDEXED", "second_value_indexed"),
            self.define_from_variant("CHUNK_CHECK_OPTIM", "checks"),
            self.define_from_variant("SHRINK_ARRAY_BUILD_EXAMPLES", "examples"),
            self.define("SHRINK_ARRAY_BUILD_TESTS", self.run_tests),
            # The target is the spec's: Spack's compiler wrapper passes its
            # -march=. Without this the project adds -march=native (-mcpu=native,
            # -tp=host) after it, and the package only runs on the build host's
            # CPU.
            self.define("CHUNK_NATIVE_TUNING", False),
            # The compiler and standard library Spack chose: no libc++ switch,
            # no mold, no Intel libm.
            self.define("CHUNK_USE_LIBCXX", False),
            self.define("CHUNK_USE_MOLD", "OFF"),
            self.define("SHRINK_INTEL_LIBM", False),
            # Nothing from the caller's environment: no --gcc-toolchain= taken
            # from $CHUNK_GCC_TOOLCHAIN_DIR (another libstdc++ than the spec's),
            # no ccache wrapped around Spack's compiler wrapper.
            self.define("CHUNK_GCC_TOOLCHAIN_DIR", ""),
            self.define("CHUNK_USE_CCACHE", "OFF"),
        ]
        if threads == "std":
            args.append(self.define("CHUNK_THREADS", "std"))
        if spec.satisfies("+tbb"):
            args.append(self.define("CHUNK_WITH_TBB", True))
        return args
