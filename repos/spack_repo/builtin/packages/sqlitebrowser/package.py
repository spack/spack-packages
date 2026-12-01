# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Sqlitebrowser(CMakePackage):
    """DB Browser for SQLite (DB4S) is a high quality, visual,
    open source tool to create, design, and edit database files
    compatible with SQLite."""

    homepage = "https://sqlitebrowser.org"
    url = "https://github.com/sqlitebrowser/sqlitebrowser/archive/v3.10.1.tar.gz"

    maintainers("robertexternbrink")

    license("GPL-3.0-only")

    version("3.13.1", sha256="1044ba67d649cabc459eb887c016f70d6a404ad651390ab33bf7859dc7f1b67b")
    version("3.12.2", sha256="645f98d38e5d128a449e93cebf03c8070f9eacd2d16b10e433a781d54a9d478a")
    version("3.10.1", sha256="36eb53bc75192c687dce298c79f1532c410ce4ecbeeacfb07b9d02a307f16bef")

    depends_on("c", type="build")  # generated
    depends_on("cxx", type="build")  # generated

    msg = "sqlitebrowser requires C++11 support"
    conflicts("%gcc@:4.8.0", msg=msg)
    conflicts("%apple-clang@:3.9", msg=msg)
    conflicts("%clang@:3.2", msg=msg)
    conflicts("%intel@:12", msg=msg)
    conflicts("%xl@:13.0", msg=msg)
    conflicts("%xl_r@:13.0", msg=msg)

    depends_on("sqlite@3:+functions", when="@:3.12")
    depends_on("qt@5.5:", when="@:3.12")

    with when("@3.13:"):
        depends_on("cmake@3.15:", type="build")
        depends_on("qt@5.5:5+gui+tools")
        depends_on("sqlite@3:")
        # Current Unix SQLite builds provide math functions without the legacy extension.
        requires("^sqlite+functions", when="^sqlite@:3.48")
        depends_on("sqlite+functions", when="platform=windows")

    def cmake_args(self):
        if self.spec.satisfies("@3.13:"):
            return [
                self.define("BUILD_STABLE_VERSION", True),
                self.define("FORCE_INTERNAL_QSCINTILLA", True),
            ]
        return []
