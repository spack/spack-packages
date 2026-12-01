# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class Jpegoptim(AutotoolsPackage):
    """jpegoptim - utility to optimize/compress JPEG files"""

    homepage = "https://www.iki.fi/tjko/projects.html"
    url = "https://github.com/tjko/jpegoptim/archive/RELEASE.1.4.6.tar.gz"

    maintainers("robertexternbrink")

    license("GPL-2.0-or-later", when="@:1.4")
    license("GPL-3.0-or-later", when="@1.5:")

    version(
        "1.5.6",
        sha256="661a808dfffa933d78c6beb47a2937d572b9f03e94cbaaab3d4c0d72f410e9be",
        url="https://github.com/tjko/jpegoptim/releases/download/v1.5.6/jpegoptim-1.5.6.tar.gz",
    )
    version("1.4.6", sha256="c44dcfac0a113c3bec13d0fc60faf57a0f9a31f88473ccad33ecdf210b4c0c52")
    version("1.4.5", sha256="53207f479f96c4f792b3187f31abf3534d69c88fe23720d0c23f5310c5d2b2f5")
    version("1.4.4", sha256="bc6b018ae8c3eb12d07596693d54243e214780a2a2303a6578747d3671f45da3")

    depends_on("c", type="build")  # generated

    depends_on("libjpeg")
