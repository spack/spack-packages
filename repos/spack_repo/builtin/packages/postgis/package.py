# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

import os

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class Postgis(AutotoolsPackage):
    """
    PostGIS is a spatial database extender for PostgreSQL object-relational
    database. It adds support for geographic objects allowing location
    queries to be run in SQL
    """

    homepage = "https://postgis.net/"
    url = "https://download.osgeo.org/postgis/source/postgis-2.5.3.tar.gz"

    maintainers("robertexternbrink")

    license("GPL-2.0-or-later")

    version("3.7.0", sha256="832bbf50f2b6f57fab053bc9676b3bfe641e5bf966cdcb28c7926f8d4b3c5e04")
    version("3.1.2", sha256="2cdd3760176926704b4eb25ff3357543c9637dee74425a49082906857c7e0732")
    version("3.0.1", sha256="5a5432f95150d9bae9215c6d1c7bb354e060482a7c379daa9b8384e1d03e6353")
    version("3.0.0", sha256="c06fd2cd5cea0119106ffe17a7235d893c2bbe6f4b63c8617c767630973ba594")
    version("2.5.3", sha256="72e8269d40f981e22fb2b78d3ff292338e69a4f5166e481a77b015e1d34e559a")

    # Refs:
    # https://postgis.net/docs/postgis_installation.html
    # https://postgis.net/source/

    depends_on("c", type="build")  # generated
    depends_on("cxx", type="build")  # generated

    depends_on("postgresql")
    depends_on("postgresql@14:19~client_only", when="@3.7")
    depends_on("geos")
    depends_on("geos@3.10:", when="@3.7:")
    depends_on("proj")
    depends_on("proj@6.1:", when="@3.7:")
    depends_on("gdal")
    depends_on("gdal@2.4:", when="@3.7:")
    depends_on("libxml2")
    depends_on("json-c")

    depends_on("sfcgal")
    depends_on("pcre", when="@:3.6")
    depends_on("gmp", when="@3.7:")
    depends_on("pkgconfig", when="@3.7:", type="build")
    depends_on("perl", type=("build", "run"))
    depends_on("protobuf-c")
    depends_on("protobuf-c@1.1:", when="@3.7:")

    def setup_build_environment(self, env: EnvironmentModifications) -> None:
        env.set("POSTGIS_GDAL_ENABLED_DRIVERS", "ENABLE_ALL")

    def setup_run_environment(self, env: EnvironmentModifications) -> None:
        env.set("POSTGIS_GDAL_ENABLED_DRIVERS", "ENABLE_ALL")

    def configure_args(self):
        args = []
        args.append("--with-sfcgal=" + str(self.spec["sfcgal"].prefix.bin) + "/sfcgal-config")
        if self.spec.satisfies("@3.7:"):
            args.append(f"--with-pgconfig={self.spec['postgresql'].prefix.bin.pg_config}")
        return args

    # By default package installs under postgresql prefix.
    # Apparently this is a known bug:
    # https://postgis.net/docs/postgis_installation.html
    # The following modifacations that fixed this issue are found in
    # Guix recipe for postgis.
    # https://git.savannah.gnu.org/cgit/guix.git/tree/gnu/packages/geo.scm#n720

    def build(self, spec, prefix):
        make(
            "bindir=" + prefix.bin,
            "libdir=" + prefix.lib,
            "pkglibdir=" + prefix.lib,
            "datadir=" + prefix.share,
            "docdir=" + prefix.share.doc,
        )

    def install(self, spec, prefix):
        args = [
            "install",
            "bindir=" + prefix.bin,
            "libdir=" + prefix.lib,
            "pkglibdir=" + prefix.lib,
            "datadir=" + prefix.share,
            "docdir=" + prefix.share.doc,
            "localedir=" + prefix.share.locale,
        ]
        if spec.satisfies("@3.7:"):
            # The upgrade helper uses PG_SHAREDIR independently of datadir.
            args.append("PG_SHAREDIR=" + prefix.share)
        make(*args)

    @run_after("install", when="@3.7:")
    def use_dynamic_library_path(self):
        # A separate extension prefix uses the server's dynamic_library_path.
        # PostgreSQL treats the upstream $libdir prefix as its own install directory.
        modules = r"\$libdir/(?=postgis(?:_raster|_sfcgal|_topology)?-3(?![0-9.]))"
        for path in find(self.prefix.share, ["*.control", "*.sql"]):
            if not os.path.islink(path):
                filter_file(modules, "", path)

    @run_before("build", when="@:3.6")
    def fix_raster_bindir(self):
        makefile = FileFilter("raster/loader/Makefile")
        makefile.filter("$(DESTDIR)$(PGSQL_BINDIR)", self.prefix.bin, string=True)
        makefile = FileFilter("raster/scripts/Makefile")
        makefile.filter("$(DESTDIR)$(PGSQL_BINDIR)", self.prefix.bin, string=True)
