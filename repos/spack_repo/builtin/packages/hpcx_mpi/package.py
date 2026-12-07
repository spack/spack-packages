# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

import os
import re

from spack_repo.builtin.build_systems.generic import Package
from spack_repo.builtin.build_systems.hpcx import add_dependencies, hpcx_dependencies, hpcx_root
from spack_repo.builtin.packages.hcoll.package import Hcoll
from spack_repo.builtin.packages.nvidia_sharp.package import NvidiaSharp
from spack_repo.builtin.packages.openmpi.package import Openmpi
from spack_repo.builtin.packages.ucc.package import Ucc
from spack_repo.builtin.packages.ucx.package import Ucx

from spack.package import *


class HpcxMpi(Package):
    """The HPC-X MPI implementation from NVIDIA/Mellanox based on OpenMPI.
    This package is for external specs only.

    The external is the HPC-X installation (the directory with ``hpcx-init.sh``), which
    bundles the Open MPI, UCX, UCC and HCOLL (and other components) that are built to work
    together. ``spack external find`` detects the components and the relationships between them
    (the dependencies below) in one go, after the environment of HPC-X was loaded::

        source /opt/hpcx/hpcx-mt-init.sh && hpcx_load   # or: module load hpcx-mt
        spack external find --not-buildable --tag hpcx

    (the load puts the components on PATH and LD_LIBRARY_PATH, where the detection looks; the
    multi-threaded UCX, ``ucx/mt``, is detected and used with either init script). The tag
    selects hpcx-mpi, openmpi, ucx, ucc, hcoll and nvidia-sharp, which have to be detected in
    one run.

    Programs have to run in the HPC-X environment (``spack load``, or a module file of the
    program), as with the ``hpcx-mt`` module of HPC-X itself: the Open MPI of HPC-X has the
    single-threaded UCX in its RUNPATH, so without ``LD_LIBRARY_PATH`` (ucx/mt first) it uses
    that one, and MPI_THREAD_MULTIPLE fails with UCX.

    The detected entries refer to the components at their prefixes with ``id`` and
    ``dependencies`` entries, so several HPC-X installations can be detected (one per run). The
    multi-threaded UCX (ucx/mt) is the dependency if there is one. Spack versions whose
    ``spack external find`` doesn't write ``id`` references put the dependencies into the spec
    string instead (``hpcx-mpi@2.52 ^openmpi@5.0.11rc1 ^ucx@1.23.0+thread_multiple ...``), which
    Spack resolves against the other externals when it reads packages.yaml: then all components
    must be detected in the same run (a reference without a matching external is an error for
    every spack command), and two entries that match a reference (e.g. two HPC-X installations
    with the same UCX build) make every concretization fail; edit the entries by hand in that
    case (``id`` and ``dependencies``, see the packages.yaml documentation).

    The environment variables that ``hpcx_load`` and the ``hpcx`` module set are set by this
    package for everything that depends on it (``%mpi=hpcx-mpi``), derived from the prefixes of
    the dependencies and of the HPC-X installation. The MPI logic (compiler wrappers, ``libs``,
    ``headers``, ``mpicc`` ...) is the one of the ``openmpi`` dependency.

    The Open MPI of HPC-X is also an ``openmpi`` external that provides ``mpi``: a spec without
    ``%mpi=hpcx-mpi`` may pick it directly, without the HPC-X environment. To always use HPC-X,
    require it::

        packages:
          mpi:
            require: [hpcx-mpi]
    """

    homepage = "https://developer.nvidia.com/networking/hpc-x"
    maintainers("mwkrentel")

    has_code = False

    # "spack external find --tag hpcx" detects the components of an HPC-X installation together
    tags = ["hpcx"]

    provides("mpi")

    # Tells apart the Open MPI builds of one HPC-X installation (the same prefix)
    variant(
        "mpi_dir",
        default="ompi5",
        values=lambda x: True,
        description="Directory of the Open MPI in the HPC-X installation: ompi5, ompi4, or the "
        "directory of a rebuild with utils/hpcx_rebuild.sh",
    )

    requires("platform=linux")

    # The components of HPC-X, which are separate externals. They are only dependencies of the
    # externals that "spack external find" detected as part of the same HPC-X installation.
    depends_on("openmpi", type=("build", "link", "run"))
    depends_on("ucx", type=("build", "link", "run"))
    depends_on("ucc", type=("build", "link", "run"))
    depends_on("hcoll", type=("build", "link", "run"))
    depends_on("nvidia-sharp", type=("build", "link", "run"))

    # The Open MPI of HPC-X is also found as an openmpi external: only an Open MPI that is part
    # of an HPC-X installation is an hpcx-mpi.
    executables = ["^ompi_info$"]

    #: Components that are not dependencies, with their variable and their directory in the
    #: HPC-X installation (the prefix)
    root_components = {
        "clusterkit": ("HPCX_CLUSTERKIT_DIR", "clusterkit"),
        "ncclnet": ("HPCX_NCCLNET_PLUGIN_DIR", "nccl_spectrum-x_plugin"),
        "rdma_sharp": ("HPCX_NCCL_RDMA_SHARP_PLUGIN_DIR", "nccl_rdma_sharp_plugin"),
    }

    #: Components that are dependencies, with their variable and package
    dependency_components = {
        "ucx": ("HPCX_UCX_DIR", "ucx"),
        "ucc": ("HPCX_UCC_DIR", "ucc"),
        "hcoll": ("HPCX_HCOLL_DIR", "hcoll"),
        "sharp": ("HPCX_SHARP_DIR", "nvidia-sharp"),
    }

    #: Search paths as set by ``hpcx_load`` (``hpcx-init.sh``) and the ``hpcx`` module: the
    #: directories of the components, from highest to lowest priority. "mpi" is the Open MPI,
    #: "tests" its tests directory.
    search_paths = (
        (
            "PATH",
            (
                ("sharp", "bin"),
                ("clusterkit", "bin"),
                ("hcoll", "bin"),
                ("ucc", "bin"),
                ("ucx", "bin"),
                ("tests", "imb"),
                ("mpi", "bin"),
            ),
        ),
        (
            "LD_LIBRARY_PATH",
            (
                ("ncclnet", "lib"),
                ("rdma_sharp", "lib"),
                ("ucc", "lib/ucc"),
                ("ucc", "lib"),
                ("ucx", "lib/ucx"),
                ("ucx", "lib"),
                ("sharp", "lib"),
                ("hcoll", "lib"),
                ("mpi", "lib"),
            ),
        ),
        (
            "LIBRARY_PATH",
            (
                ("ncclnet", "lib"),
                ("rdma_sharp", "lib"),
                ("sharp", "lib"),
                ("ucc", "lib"),
                ("ucx", "lib"),
                ("hcoll", "lib"),
                ("mpi", "lib"),
            ),
        ),
        (
            "CPATH",
            (
                ("mpi", "include"),
                ("ucc", "include"),
                ("ucx", "include"),
                ("sharp", "include"),
                ("hcoll", "include"),
            ),
        ),
        (
            "PKG_CONFIG_PATH",
            (
                ("hcoll", "lib/pkgconfig"),
                ("sharp", "lib/pkgconfig"),
                ("ucx", "lib/pkgconfig"),
                ("mpi", "lib/pkgconfig"),
            ),
        ),
        ("MANPATH", (("mpi", "share/man"),)),
    )

    #: Variables that name the prefix of Open MPI (HPCX_MPI_DIR and the ones of the module)
    mpi_prefix_variables = (
        "HPCX_MPI_DIR",
        "HPCX_OSHMEM_DIR",
        "OMPI_HOME",
        "MPI_HOME",
        "OSHMEM_HOME",
        "SHMEM_HOME",
        "OPAL_PREFIX",
        "PMIX_INSTALL_PREFIX",
    )

    #: Variables that name the prefix of Open MPI if it has PRTE/PMIx (Open MPI 5 on, not ompi4)
    mpi_directory_variables = (("PRTE_PREFIX", "share/prte"), ("PMIX_PREFIX", "share/pmix"))

    #: Variables that name a directory in the tests of Open MPI (see ``tests_prefix``)
    tests_variables = (
        ("HPCX_MPI_TESTS_DIR", ""),
        ("HPCX_OSU_DIR", "osu-micro-benchmarks"),
        ("HPCX_OSU_CUDA_DIR", "osu-micro-benchmarks-cuda"),
    )

    @classmethod
    def determine_spec_details(cls, prefix, exes_in_prefix):
        # prefix: the bin directory of an Open MPI of HPC-X (<root>/ompi5/bin, also ompi4, ompi6
        # or the <root>/<name> of a rebuild with utils/hpcx_rebuild.sh)
        root = hpcx_root(prefix, "*/bin")
        if root is None:
            return None
        version = cls.determine_hpcx_version(root)
        if version is None:
            return None
        ompi_info = join_path(prefix, "ompi_info")
        ompi_version = Openmpi.determine_version(ompi_info) if os.path.isfile(ompi_info) else None
        if not ompi_version:
            return None
        # The components are the externals at their prefixes: the Open MPI that was found, and
        # the UCX, UCC, HCOLL and SHARP as its init script sets them (the multi-threaded UCX,
        # ucx/mt, as hpcx-mt-init.sh, or the UCX of a rebuild).
        ompi_prefix = os.path.dirname(prefix)
        dependencies = [Spec.from_detection(f"openmpi@{ompi_version}", external_path=ompi_prefix)]
        dependencies += hpcx_dependencies(
            root, Ucx, Ucc, Hcoll, NvidiaSharp, mpi_prefix=ompi_prefix
        )
        mpi_dir = os.path.basename(ompi_prefix)
        spec = Spec.from_detection(f"hpcx-mpi@{version} mpi_dir={mpi_dir}", external_path=root)
        return add_dependencies(spec, dependencies)

    @classmethod
    def determine_hpcx_version(cls, root):
        """The version of the HPC-X installation in ``root``: the first line of the file VERSION
        ("HPC-X v2.52"), else the name of the directory (hpcx-v2.52-gcc-...)."""
        try:
            with open(join_path(root, "VERSION")) as f:
                match = re.match(r"\s*HPC-X\s+v?(\d+\.\d+(?:\.\d+)?)", f.readline())
            if match:
                return match.group(1)
        except OSError:
            pass
        for path in (root, os.path.realpath(root)):
            match = re.search(r"hpcx-v?(\d+\.\d+(?:\.\d+)?)(?![\d.])", os.path.basename(path))
            if match:
                return match.group(1)
        return None

    @property
    def mpi(self):
        """The Open MPI of HPC-X"""
        return self.spec["openmpi"]

    def component_prefix(self, name):
        """The prefix of a component of HPC-X ("mpi" is the Open MPI), or None."""
        if name == "mpi":
            return self.mpi.prefix
        if name in self.dependency_components:
            return self.spec[self.dependency_components[name][1]].prefix
        path = join_path(self.prefix, self.root_components[name][1])
        return path if os.path.isdir(path) else None

    @property
    def tests_prefix(self):
        """The tests of the Open MPI (only Open MPI 5 has them), or None: <mpi>/tests, else the
        ones of the Open MPI of HPC-X with the same major version (<root>/ompi5/tests), as the
        init script of a rebuild with utils/hpcx_rebuild.sh sets them."""
        stock = join_path(self.prefix, f"ompi{self.mpi.version.up_to(1)}")
        for path in (join_path(self.mpi.prefix, "tests"), join_path(stock, "tests")):
            if os.path.isdir(path):
                return path
        return None

    def make_base_environment(self, env):
        """The environment of ``hpcx_load`` that is specific to HPC-X"""
        mpi = self.mpi.prefix
        for name in self.mpi_prefix_variables:
            env.set(name, mpi)
        for name, subdir in self.mpi_directory_variables:
            if os.path.isdir(join_path(mpi, subdir)):
                env.set(name, mpi)
        tests = self.tests_prefix
        for name, subdir in self.tests_variables:
            if tests and os.path.isdir(join_path(tests, subdir)):
                env.set(name, join_path(tests, subdir) if subdir else tests)

        env.set("HPCX_DIR", self.prefix)
        env.set("HPCX_HOME", self.prefix)
        prefixes = {"mpi": mpi}
        if tests:
            prefixes["tests"] = tests
        variables = {name: var for name, (var, _) in self.root_components.items()}
        variables.update({name: var for name, (var, _) in self.dependency_components.items()})
        for name, variable in variables.items():
            prefix = self.component_prefix(name)
            if prefix:
                prefixes[name] = prefix
                env.set(variable, prefix)

        # Prepend in reverse order, so that the first one has the highest priority
        for variable, directories in self.search_paths:
            for name, subdir in reversed(directories):
                path = join_path(prefixes.get(name, ""), subdir)
                if name in prefixes and os.path.isdir(path):
                    env.prepend_path(variable, path)

    def setup_dependent_package(self, module, dependent_spec):
        # mpicc, mpicxx, mpifc and mpif77 (as far as it has them) are the ones of the Open MPI
        self.mpi.package.setup_dependent_package(module, dependent_spec)
        for name in ("mpicc", "mpicxx", "mpifc", "mpif77"):
            if hasattr(self.mpi, name):
                setattr(self.spec, name, getattr(self.mpi, name))

    @property
    def libs(self):
        return self._forward("libs")

    @property
    def headers(self):
        return self._forward("headers")

    def _forward(self, attribute):
        # Keep the query parameters (e.g. spec["mpi:cxx"].libs)
        parameters = self.spec.last_query.extra_parameters
        name = "openmpi:" + ",".join(parameters) if parameters else "openmpi"
        return getattr(self.spec[name], attribute)

    def setup_dependent_build_environment(
        self, env: EnvironmentModifications, dependent_spec: Spec
    ) -> None:
        # The Open MPI first (compiler wrappers; it unsets OPAL_*), then HPC-X (sets OPAL_PREFIX)
        self.mpi.package.setup_dependent_build_environment(env, dependent_spec)
        self.make_base_environment(env)

    def setup_dependent_run_environment(
        self, env: EnvironmentModifications, dependent_spec: Spec
    ) -> None:
        self.setup_run_environment(env)

    def setup_run_environment(self, env: EnvironmentModifications) -> None:
        self.mpi.package.setup_run_environment(env)
        self.make_base_environment(env)

    def install(self, spec, prefix):
        raise InstallError("HPC-X MPI is not buildable, it is for external specs only.")
