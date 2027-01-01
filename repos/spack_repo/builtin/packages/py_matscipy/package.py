# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyMatscipy(PythonPackage):
    """Generic Python Materials Science tools."""

    homepage = "https://github.com/libAtoms/matscipy"
    pypi = "matscipy/matscipy-1.3.1.tar.gz"
    git = "https://github.com/libAtoms/matscipy.git"

    maintainers("CISSSCO")

    license("LGPL-2.1-or-later", checked_by="CISSSCO")

    version("1.3.1", sha256="b66296fff34d63f36bbc5c23e307808c8060202016e779bf2d3fa762d8050258")
    version("1.2.0", sha256="1d0691be7e541357ec7a3363e1ed2d7289e5ef8942fbc94064567124d1fb7444")

    depends_on("c", type="build")
    depends_on("cxx", type="build")

    depends_on("python@3.10:", when="@1.3:", type=("build", "run"))
    depends_on("python@3.9:", when="@1.2", type=("build", "run"))

    depends_on("meson@1.9.0:", type="build")
    depends_on("py-meson-python@0.18.0:", type="build")

    depends_on("py-numpy@2.0.0:", type=("build", "link", "run"))

    with default_args(type=("build", "run")):
        depends_on("py-scipy@1.2.3:")
        depends_on("py-packaging")
        depends_on("py-ase@3.27.0:", when="@1.3:")
        depends_on("py-ase@3.26.0:", when="@1.2")

    @property
    def import_modules(self):
        return ["matscipy"]
