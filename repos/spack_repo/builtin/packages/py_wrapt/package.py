# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyWrapt(PythonPackage):
    """Module for decorators, wrappers and monkey patching."""

    homepage = "https://github.com/GrahamDumpleton/wrapt"
    pypi = "wrapt/wrapt-1.11.2.tar.gz"

    maintainers("robertexternbrink")

    license("BSD-2-Clause")

    version("2.5.2", sha256="551cb49e88b3722faad780303833bc4fa70685fb1773270fb98b40d39d9fddbf")
    version("2.1.2", sha256="3996a67eecc2c68fd47b4e3c564405a5777367adfd9b8abb58387b63ee83b21e")
    version("1.17.3", sha256="f66eb08feaa410fe4eebd17f2a2c8e2e46d3476e9f8c783daa8e09e0faa666d0")
    version("1.15.0", sha256="d06730c6aed78cee4126234cf2d071e01b44b915e725a6cb439a879ec9754a3a")
    version("1.14.1", sha256="380a85cf89e0e69b7cfbe2ea9f765f004ff419f34194018a6827ac0e3edfed4d")
    version("1.13.3", sha256="1fea9cd438686e6682271d36f3481a9f3636195578bab9ca3382e2f5f01fc185")
    version("1.12.1", sha256="b62ffa81fb85f4332a4f609cab4ac40709470da05643a082ec1eb88e6d9b97d7")
    version("1.11.2", sha256="565a021fd19419476b9362b05eeaa094178de64f8361e44468f9e9d7843901e1")
    version("1.11.1", sha256="4aea003270831cceb8a90ff27c4031da6ead7ec1886023b80ce0dfe0adf61533")
    version("1.10.10", sha256="42160c91b77f1bc64a955890038e02f2f72986c01d462d53cb6cb039b995cdd9")

    with default_args(type="build"):
        depends_on("c")

        # Upstream repo indicates py-setuptools@62, but a newer version
        # is required to compile this package.
        # See: https://github.com/spack/spack-packages/pull/5365
        depends_on("py-setuptools@77:", when="@2.1:")
        depends_on("py-setuptools@38.3:")

    with default_args(type=("build", "run")):
        depends_on("python@3.9:", when="@2.1:")
        depends_on("python@3.8:", when="@1.17:")
