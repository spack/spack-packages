# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyNeper(PythonPackage):
    """Python interface for Neper, a software package for polycrystal generation and meshing."""

    homepage = "https://neper.info/doc/python.html"

    url = "https://github.com/neperfepx/neper/archive/refs/tags/v7.0.1.tar.gz"

    maintainers("jcortial-safran")

    license("GPL-3.0-only", checked_by="jcortial-safran")

    version("8.0.0", sha256="d0f6e5168d33ac57fd3fc678a1a7b0a049058408f6d137fe1cfba2e5b5a152ff")
    version("7.0.1", sha256="af52494ea343df596f99303a8ebf1f2aef8acf63c00b2c7c90afccdcb7e80807")

    variant("gui", default=False, description="Enable the Neper graphical interface", when="@8:")
    # The constraint "py-pyside6@:6.10" cannot be satisfied currently because no such package is
    # available in spack.
    conflicts(
        "^py-pyside6@6.10:",
        when="+gui platform=darwin",
        msg="PySide6 6.10 and later hang the Neper GUI on macOS",
    )

    with default_args(type="build"):
        depends_on("py-setuptools@61:")

    with default_args(type=("build", "run")):
        depends_on("neper@8.0.0", when="@8.0.0")
        depends_on("neper@7.0.1", when="@7.0.1")
        depends_on("py-numpy")
        depends_on("py-h5py~mpi", when="@8:")
        depends_on("py-matplotlib", when="+gui")
        depends_on("py-pyside6", when="+gui")
        depends_on("py-pyvista", when="+gui")
        depends_on("py-pyvistaqt", when="+gui")

    build_directory = "python"
