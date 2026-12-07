# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

import os
import re

from spack_repo.builtin.build_systems.generic import Package
from spack_repo.builtin.build_systems.hpcx import hpcx_root

from spack.package import *


class NvidiaSharp(Package):
    """NVIDIA SHARP (Scalable Hierarchical Aggregation and Reduction Protocol): in-network
    collectives for NVIDIA InfiniBand. The libraries are used by HCOLL, UCC (``+sharp``) and the
    NCCL RDMA SHARP plugin. This package is for external specs only. SHARP is shipped with
    NVIDIA HPC-X (``<root>/sharp``) and DOCA-OFED (e.g. ``/opt/mellanox/sharp``).

    The detection is by ``libsharp_coll.so`` and the version in ``include/sharp/api/version.h``.
    It currently only covers the SHARP of an HPC-X installation (checked with HPC-X 2.52);
    a standalone SHARP is not detected."""

    homepage = "https://docs.nvidia.com/networking/display/sharpv3"
    has_code = False
    tags = ["hpcx"]

    # A version is needed for the dependencies on this package to be satisfiable (like hcoll);
    # external versions do not have to be listed.
    version("3.17.3")  # HPC-X 2.52

    requires("platform=linux")

    libraries = [r"libsharp_coll\.so"]

    @classmethod
    def determine_version(cls, lib):
        # <prefix>/lib/libsharp_coll.so -> <prefix>/include/sharp/api/version.h
        if not hpcx_root(os.path.dirname(lib), "sharp/lib"):
            return None
        prefix = os.path.dirname(os.path.dirname(lib))
        header = join_path(prefix, "include", "sharp", "api", "version.h")
        try:
            with open(header) as f:
                text = f.read()
        except OSError:
            return None
        values = {}
        for key in ("MAJOR", "MINOR", "REV"):
            match = re.search(r'#\s*define\s+SHARP_VERNO_%s\s+"?(\d+)"?' % key, text)
            if match:
                values[key] = match.group(1)
        if "MAJOR" not in values or "MINOR" not in values:
            return None
        return ".".join(values[k] for k in ("MAJOR", "MINOR", "REV") if k in values)

    @classmethod
    def hpcx_spec(cls, root, mpi_prefix=None):
        """Spec of the SHARP of the NVIDIA HPC-X installation in ``root`` with its prefix
        ("nvidia-sharp@3.17.3" in <root>/sharp), as a dependency of other externals, or None."""
        prefix = join_path(root, "sharp")
        version = cls.determine_version(join_path(prefix, "lib", "libsharp_coll.so"))
        if not version:
            return None
        return Spec.from_detection(f"nvidia-sharp@{version}", external_path=prefix)

    @property
    def libs(self):
        return find_libraries(
            ["libsharp_coll", "libsharp"], root=self.prefix, shared=True, recursive=True
        )

    @property
    def headers(self):
        # The headers are included as <api/sharp_coll.h> (sharp.pc: -I${includedir}/sharp)
        headers = find_headers("sharp_coll", root=self.prefix.include, recursive=True)
        headers.directories = [self.prefix.include.sharp]
        return headers

    def install(self, spec, prefix):
        raise InstallError(
            self.spec.format(
                "{name} is not installable, you need to specify "
                "it as an external package in packages.yaml"
            )
        )
