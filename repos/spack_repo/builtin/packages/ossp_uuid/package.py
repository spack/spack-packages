# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

import sys

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class OsspUuid(AutotoolsPackage):
    """OSSP uuid is a ISO-C:1999 application programming interface (API) and
    corresponding command line interface (CLI) for the generation of DCE 1.1,
    ISO/IEC 11578:1996 and RFC 4122 compliant Universally Unique Identifier
    (UUID)."""

    homepage = "http://www.ossp.org/pkg/lib/uuid"
    url = "https://www.mirrorservice.org/sites/ftp.ossp.org/pkg/lib/uuid/uuid-1.6.2.tar.gz"

    maintainers("robertexternbrink")

    license("MIT")

    version(
        "1.6.6",
        sha256="f807d37d2bf8c668275ac300d7b22f273339edc67887b411f0f55a824fbe8f08",
        url="https://git.sr.ht/~nabijaczleweli/ossp-uuid/archive/UUID_1_6_6.tar.gz",
    )
    version("1.6.2", sha256="11a615225baa5f8bb686824423f50e4427acd3f70d394765bdff32801f0fd5b0")

    depends_on("c", type="build")  # generated
    depends_on("cxx", type="build")  # generated

    with when("@1.6.6:"):
        depends_on("autoconf@2.71:", type="build")
        depends_on("automake", type="build")
        depends_on("libtool", type="build")
        depends_on("m4", type="build")
        depends_on("pkgconfig", type="build")
        depends_on("libmd")

    if sys.platform not in ["darwin", "win32"]:
        provides("uuid")

    @property
    def libs(self):
        return find_libraries("libuuid", self.prefix, recursive=True)

    @property
    def headers(self):
        return find_headers("uuid", self.prefix, recursive=True)
