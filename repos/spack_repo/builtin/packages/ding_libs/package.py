# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class DingLibs(AutotoolsPackage):
    """A meta-package that pulls in libcollection, libdhash, libini_config,
    librefarray libbasicobjects, and libpath_utils."""

    homepage = "https://pagure.io/SSSD/ding-libs"
    url = "https://github.com/SSSD/ding-libs/releases/download/0.7.0/ding-libs-0.7.0.tar.gz"

    maintainers("robertexternbrink")

    version("0.7.0", sha256="5df2f202f892b4c1a6caf87f0056398a8288b281da9d7e65cd7637978ec20ef3")
    version("0.6.1", sha256="a319a327deb81f2dfab9ce4a4926e80e1dac5dcfc89f4c7e548cec2645af27c1")
    version("0.6.0", sha256="764a211f40cbcf2c9a613fc7ce0d77799d5ee469221b8b6739972e76f09e9fad")
    # Ubuntu preserves the original 0.5.0 release archive from Pagure.
    version(
        "0.5.0",
        sha256="dab937537a05d7a7cbe605fdb9b3809080d67b124ac97eb321255b35f5b172fd",
        url="https://old-releases.ubuntu.com/ubuntu/pool/main/d/ding-libs/ding-libs_0.5.0.orig.tar.gz",
    )

    depends_on("c", type="build")  # generated
