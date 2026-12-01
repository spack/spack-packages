# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class Hivex(AutotoolsPackage):
    """Windows Registry "hive" extraction library."""

    homepage = "https://libguestfs.org"
    url = "https://libguestfs.org/download/hivex/hivex-1.3.17.tar.gz"

    maintainers("robertexternbrink")

    license("LGPL-2.1")

    version("1.3.26", sha256="e9ddc6dac63146b8ad9aa19ad80bd5a2f72b2a3f1f95abcafffe6d97c620915f")
    version("1.3.23", sha256="40cf5484f15c94672259fb3b99a90bef6f390e63f37a52a1c06808a2016a6bbd")
    version("1.3.19", sha256="5102cc5149767229dbfb436ae7b47dd85b90e0215445e42c2809cbe32e54f762")
    version("1.3.18", sha256="8a1e788fd9ea9b6e8a99705ebd0ff8a65b1bdee28e319c89c4a965430d0a7445")
    version("1.3.17", sha256="13cb4b87ab72d74d9e83e56ae0f77152312f33ee772dc84fdd86b2cb9e8c52db")

    depends_on("c", type="build")  # generated

    depends_on("diffutils", type="build")
    depends_on("perl")

    def configure_args(self):
        return ["--disable-python"]
