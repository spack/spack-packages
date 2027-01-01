# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.generic import Package

from spack.package import *


class Hive(Package):
    """
    The Apache Hive data warehouse software facilitates reading, writing,
    and managing large datasets residing in distributed storage using SQL.
    Structure can be projected onto data already in storage. A command line
    tool and JDBC driver are provided to connect users to Hive.
    """

    homepage = "https://hive.apache.org/"
    url = "https://www.apache.org/dist/hive/hive-3.1.2/apache-hive-3.1.2-bin.tar.gz"

    license("Apache-2.0", checked_by="wdconinc")

    version("4.2.1", sha256="525c2d8b8ba28b808df361a8277d2af655a257d063ea2c9799790009b843a245")
    # CVE-2026-49845, CVE-2026-53561, CVE-2026-55976
    version(
        "4.0.1",
        sha256="2bf988a1ed17437b1103e367939c25a13f64d36cf6d1c3bef8c3f319f0067619",
        deprecated=True,
    )

    depends_on("hadoop", type="run")
    depends_on("java@17:", type="run", when="@4.1:")
    depends_on("java@21:", type="run", when="@4.2:")
    # Hive 4.0 requires Java 8, Hadoop 3.5 requires Java 17
    depends_on("hadoop@:3.4", type="run", when="@4.0")

    def install(self, spec, prefix):
        install_tree(".", prefix)
