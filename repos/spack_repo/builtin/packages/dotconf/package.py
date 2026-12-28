# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class Dotconf(AutotoolsPackage):
    """dot.conf configuration file parser."""

    homepage = "https://github.com/williamh/dotconf"
    url = "https://github.com/williamh/dotconf/archive/v1.3.tar.gz"

    maintainers("robertexternbrink")

    license("LGPL-2.1-or-later")

    version("1.4.1", sha256="5922c46cacf99b2ecc4853d28a2bda4a489292e73276e604bd9cba29dfca892d")
    version("1.3", sha256="7f1ecf40de1ad002a065a321582ed34f8c14242309c3547ad59710ae3c805653")

    depends_on("c", type="build")  # generated

    depends_on("autoconf", type="build")
    depends_on("automake", type="build")
    depends_on("libtool", type="build")
    depends_on("m4", type="build")
