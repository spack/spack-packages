# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class Libraw1394(AutotoolsPackage):
    """libbraw1394 provides direct access to the IEEE 1394 bus through the
    Linux 1394 subsystem's raw1394 user space interface."""

    homepage = "https://sourceforge.net/projects/libraw1394/"
    url = "https://sourceforge.net/projects/libraw1394/files/libraw1394/1.2.0/libraw1394-1.2.0.tar.gz"

    maintainers("robertexternbrink")

    license("LGPL-2.1-or-later")

    version(
        "2.1.2",
        sha256="03ccc69761d22c7deb1127fc301010dd13e70e44bb7134b8ff0d07590259a55e",
        url="https://www.kernel.org/pub/linux/libs/ieee1394/libraw1394-2.1.2.tar.xz",
    )
    version("1.2.0", sha256="1fdcfa4c5a0938705b925d06f17da9be6ec3f8f065040bb7f33082ef3fc63fad")

    depends_on("c", type="build")  # generated
