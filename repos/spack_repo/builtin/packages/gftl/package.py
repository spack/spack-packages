# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Gftl(CMakePackage):
    """This package generates containers (Vector, Set, Map, ...) with
    Fortran interfaces. It is essentially a brute force analog of C++
    STL.

    This package, gFTL, provides a mechanism to easily create robust
    containers and associated iterators which can be used within Fortran
    applications. The primary methods are intended to be as close
    to their C++ STL analogs as possible. We have found that these
    containers are a powerful productivity multiplier for certain types
    of software development, and hope that others find them to be just
    as useful.

    Currently, the following three types of containers are provided.

    * Vector (list)
    * Set
    * Map (associated array)

    Contributions of additional containers are very much welcomed.
    """

    homepage = "https://github.com/Goddard-Fortran-Ecosystem/gFTL"
    url = "https://github.com/Goddard-Fortran-Ecosystem/gFTL/archive/refs/tags/v1.5.5.tar.gz"
    list_url = "https://github.com/Goddard-Fortran-Ecosystem/gFTL/tags"
    git = "https://github.com/Goddard-Fortran-Ecosystem/gFTL.git"

    maintainers("mathomp4", "tclune")

    license("Apache-2.0", checked_by="mathomp4")

    version("develop", branch="develop")
    version("main", branch="main")

    version("1.19.2", sha256="cf0aacb90f8213e8256982c82cc6f299f9843112de4ea48787dffe08bc3b27e9")
    version("1.19.1", sha256="ac52ff93bc38423bf6773becc9fac10ee70aec56fc8ae0b6a0b2c9b90adb1c1c")
    version("1.19.0", sha256="15f2991db73cd25801d5e7b97f054f773767fbe400f172cb4a11e9d7b054d259")
    version("1.18.0", sha256="0a38ae66b8c4e8b34d1c36c9d0782e4e6d482e211a5194be2979024e09e95c3a")
    version("1.17.0", sha256="2a86047d329297c1c6147b1619d1412259a21d9c2188e229ebf6c4e73ec51546")
    version("1.16.0", sha256="c72061a955e79a2d2fd58ddacedb5dfdf3a4a36881c53fad167830d320dbf1a6")
    version("1.15.2", sha256="1d3b7057da7057995c13055ba1149ed53e80937423b74d0ab5f40e6b85b7e6aa")
    version("1.15.1", sha256="13b9e17b7ec5e9ba19d0ee3ad1957bfa2015055b654891c6bb0bbe68b7a040d7")
    version("1.14.0", sha256="bf8e3ba3f708ea327c7eb1a5bd1afdce41358c6df1a323aba0f73575c25d5fc8")
    version("1.13.0", sha256="d8ef4bca5fb67e63dcd69e5377a0cef8336b00178a97450e79010552000d0a52")
    version("1.12.0", sha256="b50e17cb2109372819b3ee676e6e61fd3a517dc4c1ea293937c8a83f03b0cbd6")
    version("1.11.0", sha256="b28935bc077749823b1505ad8c1208360a5ba7e961d7593c17a33b11455a32a4")
    version("1.10.0", sha256="d6086e8cba2497bacdae66d301f7cdacaed9138a0055f33f8ca1b778a0cf0dc5")
    version("1.9.0", sha256="4c7cb8b1313d87eaa5cc9aae242301085aa3b12688d0fddf54061503e95e4cc0")
    version("1.8.3", sha256="5864c6a427105c1194cbc0dcbe0dad2c3d14d42b2717f0a5e1626e0d56bba8a6")
    version("1.8.2", sha256="7ee9a1db62f6dd09e533516d7dc53fbc9c8c81464bb12f6eb558ad5d3bfd85ef")
    version("1.8.1", sha256="b8171ea69b108325816472ee47068618d709a3f563959142bc58ff38908a7210")
    version("1.8.0", sha256="e99def0a9a1b3031ceff22c416bee75e70558cf6b91ce4be70b0ad752dda26c6")
    version("1.7.2", sha256="35a39a0dffb91969af5577b6dd7681379e1c16ca545f0cc2dae0b5192474d852")
    version("1.7.1", sha256="ee331ba7b30f81d4afd5b9cea69023b0c4643c2f588352bdbd82b60c7d0082dc")
    version("1.7.0", sha256="780ed951a01be932b79d3d7ecb522b70ba25dd45b1a3cc0d984897d606856e8a")
    version("1.6.1", sha256="2935d46e977ae331ba6b4f547d5ee8624f3ebb7da79475861c450b5013e89d40")
    version("1.6.0", sha256="303f459b8482cf5b323b67f2784111c9d333b6e9b253f3f78319383966ef5303")
    version("1.5.5", sha256="67ff8210f08e9f2ee6ba23c8c26336f948420db5db7fc054c3a662e9017f18a3")
    version("1.5.4", sha256="4c53e932ba8d82616b65500f403a33a14957b9266b5e931e2448f1f005990750")

    depends_on("fortran", type="build")

    depends_on("cmake@3.12:3", type="build", when="@:1.15")
    depends_on("cmake@3.24:", type="build", when="@1.16:")

    depends_on("m4", type="build")

    # gftl only works with the Fujitsu compiler from 1.12 onwards
    conflicts(
        "%fj", when="@:1.11.0", msg="gftl only works with the Fujitsu compiler from 1.12 onwards"
    )

    conflicts("%fortran=gcc@:12", when="@1.18:", msg="gftl requires GCC 13 or newer")

    # ifx 2026.0+ has a defined-assignment copy bug (worked around in 1.19.1) and
    # an optimization inliner ICE #5633 in v2 Set/Map/OrderedMap (worked around in 1.19.2)
    conflicts(
        "%fortran=oneapi@2026.0:",
        when="@:1.19.1",
        msg="gftl 1.19.2 or newer is needed to work around bugs in ifx 2026",
    )

    # gftl only works with LFortran from 1.19.0 onwards (requires LFortran >= 0.70.0)
    conflicts(
        "%fortran=lfortran",
        when="@:1.18",
        msg="gftl only works with LFortran from 1.19.0 onwards",
    )
    conflicts("%fortran=lfortran@:0.69", msg="gftl requires LFortran 0.70.0 or newer")
    # https://github.com/lfortran/lfortran/issues/20912
    conflicts(
        "%fortran=lfortran@0.71.0",
        msg="LFortran 0.71.0 has a regression with gFTL's set_impl.inc; use 0.70.x or >= 0.71.1",
    )

    variant(
        "build_type",
        default="Release",
        description="The build type to build",
        values=("Debug", "Release"),
    )
