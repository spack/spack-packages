# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class GreenSeetSolvers(CMakePackage):
    """Exact-diagonalization impurity solver (ed_solver) for the self-energy embedding
    theory (SEET) in the Green's function framework. Uses the EDLib backend and the
    green-mbpt ecosystem, replacing the former ALPSCore/ARPACK-based solvers.
    """

    # Homepage and source
    homepage = "https://www.green-phys.org"
    url = "https://github.com/Green-Phys/green-seet-solvers/archive/refs/tags/v1.0.1.tar.gz"

    # Maintainers and License info
    maintainers("egull", "gauravharsha")
    license("MIT", checked_by="gauravharsha")

    # Versions and checksums
    #
    # The upstream build uses CMake FetchContent to download its sources at
    # build time. So that Spack (not CMake) fetches, checksums and mirrors
    # them, each release declares those transitive sources as resources() and
    # cmake_args points FETCHCONTENT_SOURCE_DIR_* at the staged copies. The
    # pins for a release come from upstream at that tag: green-h5pp/green-params
    # follow GREEN_RELEASE in CMakeLists.txt; edlib is the GIT_TAG in
    # cmake/EDLibDep.cmake; cpp_arnoldi and magic_enum are pinned inside EDLib
    # and green-params respectively. Add one row per new version.
    #
    # v1.0.0 is intentionally not packaged: it fetches green-h5pp / green-params
    # from the floating origin/main branch (not reproducible).
    _fetchcontent_repos = {
        "green-h5pp": "https://github.com/Green-Phys/green-h5pp.git",
        "green-params": "https://github.com/Green-Phys/green-params.git",
        "edlib": "https://github.com/Green-Phys/EDLib.git",
        "cpp_arnoldi": "https://github.com/Q-solvers/cpp-arnoldi.git",
        "magic_enum": "https://github.com/Neargye/magic_enum.git",
    }
    _releases = {
        "1.0.1": {
            "sha256": "ed4c09e6461965dcb21d80f27e08fec171734ff735f023358eacf566bbe3e89a",
            "resources": {
                "green-h5pp": "2dbda032bd78abb18ae17af8ead8f28da63a5332",
                "green-params": "b80040fac0ae0e109622d99169480d451ab2d4d9",
                "edlib": "3cbbbd196919be71ea0838135a7ea82425238acc",
                "cpp_arnoldi": "763d8f018f12d10e4aff7d3494a27f7be490e2c7",
                "magic_enum": "e1ea11a93d0bdf6aae415124ded6126220fa4f28",
            },
        },
    }
    for _ver, _info in _releases.items():
        version(_ver, sha256=_info["sha256"])
        for _name, _commit in _info["resources"].items():
            resource(
                name=_name,
                git=_fetchcontent_repos[_name],
                commit=_commit,
                placement=_name,
                when="@" + _ver,
            )

    # Variant for MPI-parallel exact diagonalization
    variant("mpi", default=False, description="Build ed_solver with MPI support")

    # Build system dependency
    depends_on("cmake@3.27:", type="build")
    depends_on("c", type="build")
    depends_on("cxx", type="build")
    # Still needed at build time even though FetchContent no longer downloads:
    # the green-* subprojects run `git log` during configure to embed a commit
    # hash in the binary.
    depends_on("git", type="build")

    # Other dependencies
    depends_on("mpi", when="+mpi")
    depends_on("eigen@3.4.0:")
    depends_on("hdf5@1.10.0: ~mpi+hl")
    depends_on("blas")
    depends_on("lapack")

    def cmake_args(self):
        args = [
            self.define_from_variant("USE_MPI", "mpi"),
            self.define("Build_Tests", False),
        ]
        # Point CMake FetchContent at the Spack-staged resource copies so it
        # reuses them instead of cloning from GitHub at build time. The suffix
        # is the FetchContent_Declare name (uppercased), which matches each
        # resource name above.
        for name in self._fetchcontent_repos:
            source = join_path(self.stage.source_path, name)
            args.append(self.define("FETCHCONTENT_SOURCE_DIR_" + name.upper(), source))
        # Forbid CMake from downloading anything at build time: every
        # FetchContent dependency must be supplied by a resource() above. If
        # upstream adds a new one, the build fails loudly here instead of
        # silently cloning from GitHub (which would break mirror/offline use).
        args.append(self.define("FETCHCONTENT_FULLY_DISCONNECTED", True))
        if "+mpi" in self.spec:
            # Tell CMake to use Spack's MPI wrappers
            mpi = self.spec["mpi"]
            args.append(self.define("CMAKE_C_COMPILER", mpi.mpicc))
            args.append(self.define("CMAKE_CXX_COMPILER", mpi.mpicxx))
        return args
