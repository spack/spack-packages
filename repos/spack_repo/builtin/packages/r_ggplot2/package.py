# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.r import RPackage

from spack.package import *


class RGgplot2(RPackage):
    """Create Elegant Data Visualisations Using the Grammar of Graphics.

    A system for 'declaratively' creating graphics, based on "The Grammar of
    Graphics". You provide the data, tell 'ggplot2' how to map variables to
    aesthetics, what graphical primitives to use, and it takes care of the
    details."""

    cran = "ggplot2"

    maintainers("robertexternbrink")

    license("MIT")

    version("4.0.4", sha256="d3d25e95e2b0c5f777d6cef41ace54ffd7c26ebe707f278bde7c916c76d328c9")
    version("4.0.3", sha256="690224bd61642b6222adb109470988e87f786e193cca77a15c0923cf9da73fa5")
    version("4.0.2", sha256="b915244599222a71ea56e256ba3810e444424190dbc37654de08b366ef144412")
    version("3.5.2", sha256="0a30024a2ff3e569412223c8f14563ed504f3e0851de03e42d1b5f73fe1f06bf")
    version("3.5.1", sha256="7c58b424f99b3634038e6f6d1fe4b0241b8aecb50e9c50466d5590f7e3144721")
    version("3.5.0", sha256="07fa1cd4e02d409ade32e69a9088d9209f864c6ddd70fa2f904769dec21090e2")
    version("3.4.4", sha256="2d76ec065d3e604d019506f45b3b713ae20f38e47dbebfb5ba1648b47fe63e46")
    version("3.4.3", sha256="5ce29ace6be7727be434506a1c759dfc322f65b17eabeec863b93be10f91a543")
    version("3.4.2", sha256="70230aa70a2c6f844fc41dd93e5f62af6859dfed390026ae58f223637e5283ca")
    version("3.4.0", sha256="a82f9e52f974389439765f71a8206ec26e3be30a8864d2c784d5ea8abcb0473e")
    version("3.3.6", sha256="bfcb4eb92a0fcd3fab713aca4bb25e916e05914f2540271a45522ad7e43943a9")
    version("3.3.5", sha256="b075294faf3af31b18e415f260c62d6000b218770e430484fe38819bdc3224ea")
    version("3.3.3", sha256="45c29e2348dbd195bbde1197a52db7764113e57f463fd3770fb899acc33423cc")
    version("3.2.0", sha256="31b6897fb65acb37913ff6e2bdc1b57f652360098ae3aa660abdcf54f84d73b3")
    version("3.1.1", sha256="bfde297f3b4732e7f560078f4ce131812a70877e6b5b1d41a772c394939e0c79")
    version("2.2.1", sha256="5fbc89fec3160ad14ba90bd545b151c7a2e7baad021c0ab4b950ecd6043a8314")
    version("2.1.0", sha256="f2c323ae855d6c089e3a52138aa7bc25b9fe1429b8df9eae89d28ce3c0dd3969")

    with default_args(type=("build", "run")):
        depends_on("r@4.1:", when="@4:")
        depends_on("r@3.5:", when="@3.5:")
        depends_on("r@3.3:", when="@3.3.4:")
        depends_on("r@3.2:", when="@3.2:")
        depends_on("r@3.1:")

        depends_on("r-cli", when="@3.4:")

        depends_on("r-gtable@0.3.6:", when="@4:")
        depends_on("r-gtable@0.1.1:")

        depends_on("r-isoband", when="@3.3:")

        depends_on("r-lifecycle@1.0.1.1:", when="@3.4:")

        depends_on("r-rlang@1.1:", when="@3.4.2:")
        depends_on("r-rlang@1:", when="@3.4:")
        depends_on("r-rlang@0.4.10:", when="@3.3.4:")
        depends_on("r-rlang@0.3:", when="@3.2:")
        depends_on("r-rlang@0.2.1:", when="@3.1:")
        depends_on("r-rlang", when="@3:")

        depends_on("r-s7", when="@4:")

        depends_on("r-scales@1.4:", when="@4:")
        depends_on("r-scales@1.3:", when="@3.5:")
        depends_on("r-scales@1.2:", when="@3.4:3.4.4")
        depends_on("r-scales@0.5:", when="@3:")
        depends_on("r-scales@0.4.1:", when="@2.2:")
        depends_on("r-scales@0.3:")

        depends_on("r-vctrs@0.6:", when="@3.5.1:")
        depends_on("r-vctrs@0.5:", when="@3.4:")

        depends_on("r-withr@2.5.0:", when="@3.4.0:")
        depends_on("r-withr@2:", when="@3:")

        # Historical dependencies
        depends_on("r-digest", when="@:3.3")
        depends_on("r-glue", when="@3.3:3")
        depends_on("r-lazyeval", when="@2.2:3.2")
        depends_on("r-mass", when="@:3")
        depends_on("r-mgcv", when="@3")
        depends_on("r-plyr@1.7.1:", when="@:3.1")
        depends_on("r-reshape2", when="@:3.2")
        depends_on("r-tibble", when="@2.2:3")
        depends_on("r-viridislite", when="@3:3.2")

    # R 4.4 changed the way version comparison works causing following build error:
    #   > Error in .make_numeric_version(x, strict, .standard_regexps()$valid_numeric_version) :
    #       invalid non-character version specification 'x' (type: double)
    conflicts("^r@4.4:", when="@3:3.4.2")  # approximate

    # R 4.6 no longer accepts "structure(NULL, ...)"
    #   > Error in structure(NULL, class = "waiver") :
    #       attempt to set an attribute on NULL
    conflicts("^r@4.6:", when="@2.1")
