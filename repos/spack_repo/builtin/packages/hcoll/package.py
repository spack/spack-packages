# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

import os
import re

from spack_repo.builtin.build_systems.generic import Package
from spack_repo.builtin.build_systems.hpcx import hpcx_references, hpcx_root
from spack_repo.builtin.packages.nvidia_sharp.package import NvidiaSharp

from spack.package import *


class Hcoll(Package):
    """Modern interface for Mellanox Fabric Collective Accelerator (FCA). FCA
    is a MPI-integrated software package that utilizes CORE-Direct technology
    for implementing the MPI collective communications.

    This package is for external specs only. ``spack external find`` currently detects only the
    HCOLL of an NVIDIA HPC-X installation (``<root>/hcoll``, next to ``<root>/hpcx-init.sh``);
    other installations have to be added to packages.yaml by hand."""

    homepage = "https://developer.nvidia.com/networking/hpc-x"
    has_code = False
    tags = ["hpcx"]

    # To get the version number
    # grep HCOLL_VERNO_STRING path/include/hcoll/api/hcoll_version.h
    # (this is also what external detection does, for an HPC-X installation)
    version("4.8.3230")  # HPC-X 2.21, UCX 1.18
    version("4.8.3228")  # HPC-X 2.20, UCX 1.17
    version("4.8.3227")  # HPC-X 2.18/2.19, UCX 1.16/1.17
    version("4.8.3223")  # HPC-X 2.16/2.17, UCX 1.15/1.16
    version("4.8.3221")  # HPC-X 2.14/2.15, UCX 1.15
    version("4.8.3220")  # HPC-X 2.13, UCX 1.14
    version("4.8.3217")  # HPC-X 2.12, UCX 1.14
    version("4.7.3208")  # HPC-X 2.11, UCX 1.13
    version("4.7.3202")  # HPC-X 2.10, UCX 1.12
    version("4.7.3199")  # HPC-X 2.9, UCX 1.11
    version("3.9.1927")

    # ucx throws warnings when running alongside the wrong version of hcoll
    # commented out until a working solution is found
    # requires("ucx@1.18", when="@4.8.3230")
    # requires("ucx@1.17", when="@4.8.3228")
    # requires("ucx@1.16:1.17", when="@4.8.3227")
    # requires("ucx@1.15:1.16", when="@4.8.3223")
    # requires("ucx@1.15", when="@4.8.3221")
    # requires("ucx@1.14", when="@4.8.3217:4.8.3220")
    # requires("ucx@1.13", when="@4.7.3208")
    # requires("ucx@1.12", when="@4.7.3202")
    # requires("ucx@1.11", when="@4.7.3199")

    # HCOLL needs to be added as an external package to SPACK. For this, the
    # config file packages.yaml needs to be adjusted:
    #
    # packages:
    #   hcoll:
    #     buildable: False
    #     externals:
    #     - spec: hcoll@3.9.1927
    #       prefix: /opt/mellanox/hcoll (path to your HCOLL installation)

    # The SHARP of HPC-X is a run-time plugin (hmca_sharp_sharp.so). Only HPC-X trees record it.
    depends_on("nvidia-sharp", type=("link", "run"))

    libraries = [r"libhcoll\.so"]

    @classmethod
    def determine_version(cls, lib):
        # <prefix>/lib/libhcoll.so -> <prefix>/include/hcoll/api/hcoll_version.h
        # Only the HCOLL of an HPC-X installation is detected for now.
        if not hpcx_root(os.path.dirname(lib), "hcoll/lib"):
            return None
        prefix = os.path.dirname(os.path.dirname(lib))
        header = join_path(prefix, "include", "hcoll", "api", "hcoll_version.h")
        try:
            with open(header) as f:
                text = f.read()
        except OSError:
            return None
        match = re.search(r'#\s*define\s+HCOLL_VERNO_STRING\s+"([0-9][^"]*)"', text)
        return match.group(1) if match else None

    @classmethod
    def determine_variants(cls, libs, version):
        # In an HPC-X installation (<root>/hcoll/lib), HCOLL uses the SHARP next to it. The
        # reference to it is resolved when packages.yaml is read, so it has to be detected in
        # the same "spack external find" run (see hpcx-mpi).
        root = hpcx_root(os.path.dirname(next(iter(libs))), "hcoll/lib")
        return " ".join(hpcx_references(root, NvidiaSharp)) if root else ""

    @classmethod
    def hpcx_spec(cls, root):
        """Spec string of the HCOLL of the NVIDIA HPC-X installation in ``root``
        ("hcoll@4.8.3236"), as detected by ``spack external find``, or None."""
        version = cls.determine_version(join_path(root, "hcoll", "lib", "libhcoll.so"))
        return f"hcoll@{version}" if version else None

    def install(self, spec, prefix):
        raise InstallError(
            self.spec.format(
                "{name} is not installable, you need to specify "
                "it as an external package in packages.yaml"
            )
        )
