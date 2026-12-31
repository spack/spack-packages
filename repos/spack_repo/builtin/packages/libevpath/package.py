# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Libevpath(CMakePackage):
    """EVpath is an event transport middleware layer designed to allow
    for the easy implementation of overlay networks, with
    active data processing, routing and management at all points
    in the overlay. EVPath is designed for high performance systems.
    """

    homepage = "https://github.com/GTkorvo/evpath"
    url = "https://github.com/GTkorvo/evpath/archive/v4.1.1.tar.gz"
    git = "https://github.com/GTkorvo/evpath.git"

    maintainers("eisenhauer", "vicentebolea")

    version("develop", branch="master")
    version("5.1.7", sha256="f79d089be733b308bb21b8924f1bcaefeb6a7cf62f90b63bb802394386f3e4aa")
    version("5.1.6", sha256="d73c31adcfae1566166138055ced385eec3ba739b3a9145a6c8414d3701a5c56")
    version("5.1.5", sha256="b3974ba393bc934bca898190cfc11f66cc3f3b8ac1d9bda18879bb19ae968217")
    version("5.1.4", sha256="4ab8fbf33668f7e9fb171e3eb4b915a080ab053611ffd4c4404b4200f39fde8c")
    version("5.1.3", sha256="d3f585542bc579a3746700def094b3161134d447b44eaf895bf0d5332dfa903e")
    version("5.0.0", sha256="e55a3f888352b5deeb1a56e3e1b524cf5dc1226c3172163e418626d75a0ee297")

    with default_args(deprecated=True):
        version("4.4.0", sha256="c8d20d33c84d8d826493f453760eceb792d601734ff61238662c16fa6243dc29")
        version("4.2.4", sha256="070698a068798e2e34dd73debb936cf275af23987a4cb0d06aa3e50c481042ff")
        version("4.2.1", sha256="c745946f2ecff65bfc80978c2038c37c3803076064cfd29ea3023d671c950770")
        version("4.1.2", sha256="2c0d5acc0e1c5aadd32d7147d2f0ce26220e3870e21c7d5429372d8f881e519e")
        version("4.1.1", sha256="cfc9587f98c1f057eb25712855d14311fd91d6284151eee7bd8936c4ff7ee001")

    variant("enet_transport", default=False, description="Build an ENET transport for EVpath")
    variant("shared", default=True, when="@5:", description="Build shared libraries")
    variant(
        "libfabric", default=False, when="@5:", description="Build the libfabric (RDMA) transport"
    )

    depends_on("c", type="build")  # generated
    depends_on("cxx", type="build")  # generated

    depends_on("gtkorvo-enet", when="@4.4.0: +enet_transport")
    depends_on("gtkorvo-enet@1.3.13", when="@:4.2.4 +enet_transport")
    depends_on("libffs")
    depends_on("libffs@:3.2", when="@:5.0")
    depends_on("gtkorvo-atl@2.4.2:", when="@5.1.7:")
    depends_on("libfabric", when="+libfabric")
    depends_on("pkgconfig", type="build", when="+libfabric")
    # 5.0 requires dill 3.x when FFS has code generation, so it fails to configure with dill 4
    depends_on("gtkorvo-dill@:3", when="@:5.0")

    def cmake_args(self):
        args = ["-DTARGET_CNL=1"]
        if self.spec.satisfies("@5:"):
            args.append(self.define_from_variant("BUILD_SHARED_LIBS", "shared"))
            args.append(self.define_from_variant("EVPATH_USE_LIBFABRIC", "libfabric"))
        elif self.spec.satisfies("@4.4.0"):
            args.append("-DBUILD_SHARED_LIBS=OFF")
        else:
            args.append("-DENABLE_BUILD_STATIC=STATIC")

        if self.spec.satisfies("@5.0.0:"):
            args.append(self.define("BUILD_TESTING", self.run_tests))
        else:
            args.append(self.define("ENABLE_TESTING", self.run_tests))

        args.append("-DCMAKE_POSITION_INDEPENDENT_CODE=TRUE")

        return args
