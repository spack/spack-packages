# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyGeopandas(PythonPackage):
    """GeoPandas is an open source project to make working with geospatial
    data in python easier. GeoPandas extends the datatypes used by pandas
    to allow spatial operations on geometric types. Geometric operations are
    performed by shapely. Geopandas further depends on fiona for file access
    and descartes and matplotlib for plotting."""

    homepage = "https://geopandas.org/"
    pypi = "geopandas/geopandas-0.8.1.tar.gz"
    git = "https://github.com/geopandas/geopandas.git"

    license("BSD-3-Clause")
    maintainers("adamjstewart")

    version("main", branch="main")
    version("1.2.1", sha256="777f8925eae4c6203e9757ad8bdc45c3aba54a8ca1fcb61e9a977a55547bd38c")
    version("1.2.0", sha256="72425b0dec1b77122b1e00f72c2b3b91f320cf0331ae236d37e26865e8808628")
    version("1.1.4", sha256="06f2890a07e1a239047daa14b486a7c6ae5ce82dcf7405e13c46bf31f5d0dd66")
    version("1.1.3", sha256="91a31989b6f566012838d21d5f8033f37dce882079ccb7cfdc40d5ccce7f284f")
    version("1.1.2", sha256="33f7b33565c46a45b8459a2ab699ec943fdbb5716e58e251b3c413cf7783106c")

    # SQL injection vulnerability
    # Reported: https://github.com/geopandas/geopandas/issues/3679
    # Fixed: https://github.com/geopandas/geopandas/pull/3681
    with default_args(deprecated=True):
        version("1.1.1", sha256="1745713f64d095c43e72e08e753dbd271678254b24f2e01db8cdb8debe1d293d")
        version("1.1.0", sha256="d176b084170539044ce7554a1219a4433fa1bfba94035b5a519c8986330e429e")
        version("1.0.1", sha256="b8bf70a5534588205b7a56646e2082fb1de9a03599651b3d80c99ea4c2ca08ab")
        version("1.0.0", sha256="386d42c028047e2b0f09191d7859268304761c4711a247173a88891b6161f711")
        version(
            "0.14.3", sha256="748af035d4a068a4ae00cab384acb61d387685c833b0022e0729aa45216b23ac"
        )
        version(
            "0.11.1", sha256="f0f0c8d0423d30cf81de2056d853145c4362739350a7f8f2d72cc7409ef1eca1"
        )
        version(
            "0.11.0", sha256="562fe7dc19a6e0f61532d654c4752f7bf46e0714990c5844fe3de3f9c99cb873"
        )
        version(
            "0.10.2", sha256="efbf47e70732e25c3727222019c92b39b2e0a66ebe4fe379fbe1aa43a2a871db"
        )
        version(
            "0.10.1", sha256="6429ee4e0cc94f26aff12139445196ef83fe17cadbe816925508a1799f60a681"
        )
        version(
            "0.10.0", sha256="3ba1cb298c8e27112debe1d5b7898f100c91cbdf66c7dbf39726d63616cf0c6b"
        )
        version("0.9.0", sha256="63972ab4dc44c4029f340600dcb83264eb8132dd22b104da0b654bef7f42630a")
        version("0.8.2", sha256="aa9ae82e4e6b52efa244bd4b8bd2363d66693e5592ad1a0f52b6afa8c36348cb")
        version("0.8.1", sha256="e28a729e44ac53c1891b54b1aca60e3bc0bb9e88ad0f2be8e301a03b9510f6e2")
        version("0.5.0", sha256="d075d2ab61a502ab92ec6b72aaf9610a1340ec24ed07264fcbdbe944b9e68954")
        version("0.4.0", sha256="9f5d24d23f33e6d3267a633025e4d9e050b3a1e86d41a96d3ccc5ad95afec3db")
        version("0.3.0", sha256="e63bb32a3e516d8c9bcd149c22335575defdc5896c8bdf15c836608f152a920b")

    with default_args(type="build"):
        # https://github.com/geopandas/geopandas/pull/3747
        depends_on("py-hatchling@1.5:", when="@1.2:")
        depends_on("py-hatch-vcs", when="@1.2:")

        # Historical dependencies
        # https://github.com/geopandas/geopandas/pull/3746
        depends_on("py-setuptools@77:", when="@1.1.3:1.1")
        depends_on("py-setuptools@61:", when="@0.14:1.1")
        depends_on("py-setuptools", when="@:1.1")

    with default_args(type=("build", "run")):
        depends_on("python@3.11:", when="@1.2:")
        depends_on("py-numpy@2.0:", when="@1.2:")
        depends_on("py-numpy@1.24:", when="@1.1:")
        depends_on("py-numpy@1.22:", when="@0.14.4:")
        depends_on("py-numpy")
        depends_on("py-pyogrio@0.8:", when="@1.2:")
        depends_on("py-pyogrio@0.7.2:", when="@1:")
        depends_on("py-packaging", when="@0.11:")
        depends_on("py-pandas@2.2:", when="@1.2:")
        depends_on("py-pandas@2.0:", when="@1.1:")
        depends_on("py-pandas@1.4:", when="@0.14:")
        depends_on("py-pandas@1.0:", when="@0.11:")
        depends_on("py-pandas@0.25:", when="@0.10:")
        depends_on("py-pandas@0.24:", when="@0.9:")
        depends_on("py-pandas@0.23:", when="@0.6:")
        depends_on("py-pandas")
        # https://github.com/geopandas/geopandas/pull/3621
        depends_on("py-pandas@:2", when="@:1.1.1")
        depends_on("py-pyproj@3.7:", when="@1.2:")
        depends_on("py-pyproj@3.5:", when="@1.1:")
        depends_on("py-pyproj@3.3:", when="@0.14:")
        depends_on("py-pyproj@2.6.1.post1:", when="@0.11:")
        depends_on("py-pyproj@2.2:", when="@0.7:")
        depends_on("py-pyproj")
        depends_on("py-shapely@2.1:", when="@1.2:")
        depends_on("py-shapely@2.0:", when="@1:")
        depends_on("py-shapely@1.8:", when="@0.14:")
        depends_on("py-shapely@1.7:", when="@0.11:")
        depends_on("py-shapely@1.6:", when="@0.9:")
        depends_on("py-shapely@:1", when="@:0")

        # Historical dependencies
        depends_on("py-fiona@1.8.21:", when="@0.14:0")
        depends_on("py-fiona@1.8:", when="@0.9:0")
        depends_on("py-fiona", when="@:0")
