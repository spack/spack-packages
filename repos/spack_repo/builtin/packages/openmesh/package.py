# SPDX-FileCopyrightText: 2026 Michael Zikeli <michael.zikeli@fau.de>
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Openmesh(CMakePackage):
    """OpenMesh is a generic and efficient data structure for representing and
    manipulating polygonal meshes."""

    homepage = "https://www.graphics.rwth-aachen.de/software/openmesh/"
    url = "https://www.graphics.rwth-aachen.de/media/openmesh_static/Releases/11.0/OpenMesh-11.0.0.tar.gz"
    git = "https://gitlab.vci.rwth-aachen.de:9000/OpenMesh/OpenMesh.git"

    license("BSD-3-Clause")

    version("11.0.0", sha256="c7f35d29673e6dbb6d65b214c10c4c6249521a8f1e8f8db6e8bdc2eed798aedc")

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("cmake@3.10:", type="build")

    def url_for_version(self, version):
        return (
            "https://www.graphics.rwth-aachen.de/media/openmesh_static/Releases/"
            f"{version.up_to(2)}/OpenMesh-{version}.tar.gz"
        )

    def cmake_args(self):
        return [self.define("BUILD_APPS", False), self.define("OPENMESH_DOCS", False)]
