# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class Stress(AutotoolsPackage):
    """stress is a deliberately simple workload generator for POSIX systems.
    It imposes a configurable amount of CPU, memory, I/O, and disk stress on
    the system. It is written in C, and is free software licensed under the
    GPLv2."""

    homepage = "https://github.com/resurrecting-open-source-projects/stress"
    url = "https://github.com/javiroman/system-stress/archive/v1.0.4.tar.gz"

    maintainers("robertexternbrink")

    license("GPL-2.0-or-later")

    version(
        "1.0.7",
        sha256="80d966622c4e8d0981f64f56c06a191ef7c9a32c2660b3b957ef7f014dfd78cd",
        url="https://github.com/resurrecting-open-source-projects/stress/releases/download/1.0.7/stress-1.0.7.tar.gz",
    )
    version("1.0.4", sha256="b03dbb9664d7f8dcb3eadc918c2e8eb822f5a3ba47d9bd51246540bac281bd75")

    depends_on("c", type="build")  # generated
