# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyTypeshedClient(PythonPackage):
    """A library for accessing stubs in typeshed."""

    homepage = "https://github.com/JelleZijlstra/typeshed_client"
    pypi = "typeshed-client/typeshed_client-2.1.0.tar.gz"

    maintainers("robertexternbrink")

    license("MIT")

    version("2.15.0", sha256="c1546a777054bee2128e27bb50b455400a18f80962a503d53507daece5c3eb45")
    version("2.1.0", sha256="da1969ec48c342197ddec655c873100ece38fd93e6827a1e6377793a16526f28")

    depends_on("py-setuptools@42:", type="build")
    depends_on("py-wheel", type="build")
    depends_on("python@3.9:", when="@2.8:", type=("build", "run"))
    depends_on("py-importlib-resources@1.4:", when="@:2.12", type=("build", "run"))
    depends_on("py-typing-extensions@4.5:", when="@2.5:", type=("build", "run"))
