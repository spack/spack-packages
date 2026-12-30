# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class RobinMap(CMakePackage):
    """Header-only C++ hash map and hash set using Robin Hood hashing."""

    homepage = "https://github.com/Tessil/robin-map"
    url = "https://github.com/Tessil/robin-map/archive/refs/tags/v1.4.1.tar.gz"

    license("MIT")

    version("1.4.1", sha256="0e3f53a377fdcdc5f9fed7a4c0d4f99e82bbb64175233bd13427fef9a771f4a1")

    depends_on("cxx", type="build")
    depends_on("cmake@3.10:", type="build")
