# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack_repo.builtin.build_systems.cuda import CudaPackage

from spack.package import *

# green-mbpt's CMake build uses FetchContent for the other Green components. Spack fetches them
# instead: these are the commits of the release tag in GREEN_RELEASE.txt of each version.
# When adding a version, add its commits here.
green_components = {
    "1.1.0": {
        "green-utils": "380390e8dbe334f99ec4a381ecba8eaae8805fee",
        "green-ndarray": "98211e04d39257b553c0fdf50c770ddc58ee2031",
        "green-h5pp": "2dbda032bd78abb18ae17af8ead8f28da63a5332",
        "green-params": "b80040fac0ae0e109622d99169480d451ab2d4d9",
        "green-grids": "27f0462de16e4736f0344f83b54a644a53ca38b2",
        "green-symmetry": "e26b5d9680fcbc1d05534287ce6fad19f6a85a4e",
        "green-opt": "234ddf6c7722a22845a182a572297f70ea14a857",
        "green-sc": "490f5fd3233dab41d152e49981b368bd70de762a",
        "green-impurity": "d6ce42da30f44ecee400e862244462c1c6a61121",
        "green-gpu": "a77db4a8645357873a454ce08cf4602e61af4098",
    },
    "1.0.0": {
        "green-utils": "440f1d521e25c754c1bcbf0df74f9fc6abd889dc",
        "green-ndarray": "17d9805aed28d30c345875901de0b2cd944134ef",
        "green-h5pp": "ec30bfefbc4968d3f0df135dde0db20a9d5a6f51",
        "green-params": "b40eae5b78e18d560c8b7aaf8698a1f124d83dbf",
        "green-grids": "e9e4b144e72307640de5bd1192f02a8cb5a7a2e3",
        "green-symmetry": "1dac18d4baac2494daec359b40bedc7bc8b63720",
        "green-opt": "f76d8d98cfe945c1d14d49624515d20fe3d0afef",
        "green-sc": "2a14dc26c48d68f936421f1a8c263a378bbf0bfb",
        "green-impurity": "9e1e566efa0754a6d1ae0a46ff672a07b9294bbc",
        "green-gpu": "52df6a1705a5274f710b2f24e974d6dd9bc34c56",
    },
    "0.3.2-patch1": {
        "green-utils": "c6f8b5bd11bf23f664c3b51ee1c50a5ec6a110cd",
        "green-ndarray": "66f59d3cdb55f09a27687f6213282004a4e2cb30",
        "green-h5pp": "9863bfa227979103585da213dd3a8b58061eb94a",
        "green-params": "14d98185b81c0498bbc9872cc1d12715d55a85af",
        "green-grids": "e93e2cabe109305ce9f43bf7536321d8ab7aec7f",
        "green-symmetry": "8dc731248c0c4c2622db649b1d90908dd9918468",
        "green-opt": "3a73f88b89327c9507cca40f5fbeb188c521f79a",
        "green-sc": "c5925f53ec213baa3f1b13e8fadf4fc890b55f57",
        "green-gpu": "fae769b586424a1e0395eb9c3dd4de125f2115fe",
    },
}


class GreenMbpt(CMakePackage, CudaPackage):
    """GreenMbpt (green-mbpt) provides weak-coupling perturbation expansion and self-energy
    embedding solvers for electronic-structure simulations using Green's function methods.
    """

    # Homepage and source
    homepage = "https://www.green-phys.org"
    url = "https://github.com/Green-Phys/green-mbpt/archive/refs/tags/v0.3.1.tar.gz"

    # Maintainers and License info
    maintainers("egull", "gauravharsha")
    license("MIT", checked_by="egull")

    # Versions and checksums
    version("1.1.0", sha256="c9231682c29cd477a76b580c305249bf6a013b2819cb040cee6ed872ebf73c66")
    version("1.0.0", sha256="cad56c46a1297088f3c484605b7d1dda36b6a7d80bc401d18fe9f7a4ad51acdc")
    version(
        "0.3.2-patch1",
        sha256="d8406553cc19ffb75e4bf626427a1c1c63338930fbd678f6d0ee84032945f985",
        url="https://github.com/Green-Phys/green-mbpt/archive/refs/tags/0.3.2-patch1.tar.gz",
    )
    # @:0.3.1 fetch the main branches of the other Green components, and no longer compile
    version(
        "0.3.1",
        sha256="a7f80bf722fefeb275f66d348c3e756ac0e29b8dd3b67376696587b66e338521",
        deprecated=True,
    )
    version(
        "0.3.0",
        sha256="181873fa442831d21662cf38c15f30ae97d89c07c5256d45232774a5c072574d",
        deprecated=True,
    )

    for _version, _components in green_components.items():
        for _name, _commit in _components.items():
            resource(
                name=_name,
                git=f"https://github.com/Green-Phys/{_name}.git",
                commit=_commit,
                placement=_name,
                when=f"@{_version}+cuda" if _name == "green-gpu" else f"@{_version}",
            )
        # Dependency of green-params (v0.9.3)
        resource(
            name="magic_enum",
            git="https://github.com/Neargye/magic_enum.git",
            commit="e1ea11a93d0bdf6aae415124ded6126220fa4f28",
            placement="magic_enum",
            when=f"@{_version}",
        )

    # Variant for CUDA Kernels
    variant("cuda", default=False, description="Enable CUDA support (requires CUDAToolkit >= 12)")
    conflicts(
        "cuda_arch=none",
        when="+cuda",
        msg="A value for cuda_arch must be specified. Add cuda_arch=XX."
        "Visit https://developer.nvidia.com/cuda-gpus to find out the architecture of your GPU."
        "You can also run `nvidia-smi` on the compute nodes if the NVIDIA drivers are installed.",
    )

    # Build system dependency
    depends_on("cmake@3.27:", type="build")
    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("git", type="build")

    # Other dependencies
    depends_on("mpi")
    depends_on("eigen@3.4.0:")
    # The eigen upper bound was a precaution for untested newer releases; it is
    # only kept for @:1.0.0. @1.1.0: builds against newer eigen as well.
    depends_on("eigen@:4.9.0", when="@:1.0.0")
    depends_on("hdf5@1.10.0: ~mpi+hl")
    depends_on("blas")

    # From @1.1.0 the SEET embedding workflow drives the external ed_solver,
    # which ships in the separate green-seet-solvers package. It is a separate
    # executable invoked at runtime (not linked), so this is a run dependency.
    depends_on("green-seet-solvers", type="run", when="@1.1.0:")
    # green-mbpt@1.1.0's SEET embedding misbehaves against an MPI-enabled
    # ed_solver, so pin the solver to its serial (~mpi) build for that release.
    # green-seet-solvers itself stays mpi-agnostic; this only constrains the
    # edge, and prevents an already-installed +mpi solver from being reused here.
    depends_on("green-seet-solvers~mpi", type="run", when="@1.1.0")

    # CUDA variant dependency
    depends_on("cuda@12:12.9", when="+cuda")

    def cmake_args(self):
        args = []
        # Tell CMake to use Spack's MPI wrappers
        mpi = self.spec["mpi"]
        args.append(self.define("CMAKE_C_COMPILER", mpi.mpicc))
        args.append(self.define("CMAKE_CXX_COMPILER", mpi.mpicxx))
        args.append(self.define("Build_Tests", "OFF"))  # Disable building tests by default
        if str(self.version) in green_components:
            # Use the sources fetched by Spack, and fail instead of downloading anything else
            args.append(self.define("FETCHCONTENT_FULLY_DISCONNECTED", True))
            for name in [*green_components[str(self.version)], "magic_enum"]:
                if name == "green-gpu" and "~cuda" in self.spec:
                    continue
                source = join_path(self.stage.source_path, name)
                args.append(self.define(f"FETCHCONTENT_SOURCE_DIR_{name.upper()}", source))
        if "+cuda" in self.spec:
            args.append(self.define("CUSTOM_KERNELS", "https://github.com/Green-Phys/green-gpu"))
            args.append(self.define("GPU_ARCHS", self.spec.variants["cuda_arch"].value[0]))
        return args

    def setup_run_environment(self, env):
        # Set environment variable for GreenMbpt
        env.set("GREENMBPT_ROOT", self.prefix)
