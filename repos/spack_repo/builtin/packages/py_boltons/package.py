# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyBoltons(PythonPackage):
    """When they're not builtins, they're boltons.

    Functionality that should be in the standard library. Like builtins,
    but Boltons.

    Otherwise known as, "everyone's util.py," but cleaned up and tested.
    """

    homepage = "https://boltons.readthedocs.io/"
    pypi = "boltons/boltons-16.5.1.tar.gz"

    version("26.2.0", sha256="d39cfd15c1a1c3bd4d705c82252fa9edb8e4f5e8cc039f8e39afac7b1b47e92c")
    version("23.0.0", sha256="8c50a71829525835ca3c849c7ed2511610c972b4dddfcd41a4a5447222beb4b0")
    version("16.5.1", sha256="fcded58596fa79bd1ada4488178e79fd11c7cb449f29ff9a6532411fb2db19b7")

    depends_on("python@3.7:", when="@24:", type=("build", "run"))
    depends_on("py-flit-core@3.2:", when="@25:", type="build")
    depends_on("py-flit-core@:3", when="@25:", type="build")
    depends_on("py-setuptools", when="@:24", type="build")
