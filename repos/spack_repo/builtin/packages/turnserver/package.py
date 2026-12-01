# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class Turnserver(AutotoolsPackage):
    """coturn TURN server project."""

    homepage = "https://github.com/coturn/coturn"
    url = "https://github.com/coturn/coturn/archive/4.6.2.tar.gz"

    maintainers("robertexternbrink")

    license("BSD-3-Clause", checked_by="wdconinc")

    version("4.19.2", sha256="2c80e4dffd0eb410951ba469f5cf8bd9b4a0658afc72d816f5c519c0c988d75c")
    version(
        "4.6.2",
        sha256="13f2a38b66cffb73d86b5ed24acba4e1371d738d758a6039e3a18f0c84c176ad",
        deprecated=True,
    )
    version(
        "4.5.1.3",
        sha256="408bf7fde455d641bb2a23ba2df992ea0ae87b328de74e66e167ef58d8e9713a",
        url="https://coturn.net/turnserver/v4.5.1.3/turnserver-4.5.1.3.tar.gz",
        deprecated=True,
    )

    patch("configure-tmpdir.patch", when="@=4.19.2")

    depends_on("c", type="build")

    depends_on("pkgconfig", type="build")
    depends_on("libevent@2:+openssl")
    depends_on("openssl")
