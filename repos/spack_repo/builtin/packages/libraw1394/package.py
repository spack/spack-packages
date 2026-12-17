# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class Libraw1394(AutotoolsPackage):
    """libbraw1394 provides direct access to the IEEE 1394 bus through the
    Linux 1394 subsystem's raw1394 user space interface."""

    homepage = "https://sourceforge.net/projects/libraw1394/"
    url = "https://www.kernel.org/pub/linux/libs/ieee1394/libraw1394-2.1.2.tar.xz"

    maintainers("robertexternbrink")

    license("LGPL-2.1-or-later")

    version("2.1.2", sha256="03ccc69761d22c7deb1127fc301010dd13e70e44bb7134b8ff0d07590259a55e")
    version("1.2.0", sha256="fd27921d58e0705dcb8e6f0c2a4e44ef117d079794c87ef36ff8150cd4dd148d")

    depends_on("c", type="build")  # generated
