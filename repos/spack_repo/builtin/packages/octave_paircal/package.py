# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)
from spack_repo.builtin.build_systems.octave import OctavePackage

from spack.package import *


class OctavePaircal(OctavePackage):
    """Diagnose fractional score calibration and unequal event weighting in Octave."""

    homepage = "https://github.com/poyeshsoftware/paircal"
    url = "https://github.com/poyeshsoftware/paircal/releases/download/v0.1.1/paircal-0.1.1.tar.gz"

    maintainers("poyeshsoftware")
    license("MIT")

    version("0.1.1", sha256="4cc53d29659646fd4fb119e77f52f5fdb670ceae7e1465d72d2f8c7ff2d64ade")

    extends("octave@6.1.0:")
