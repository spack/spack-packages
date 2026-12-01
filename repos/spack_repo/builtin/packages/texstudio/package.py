# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack_repo.builtin.build_systems.qmake import QMakePackage

from spack.package import *


class Texstudio(QMakePackage, CMakePackage):
    """TeXstudio is a fully featured LaTeX editor, whose goal is to make
    writing LaTeX documents as easy and comfortable as possible."""

    homepage = "https://www.texstudio.org"
    url = "https://github.com/texstudio-org/texstudio/archive/2.12.16.tar.gz"
    git = "https://github.com/texstudio-org/texstudio.git"

    maintainers("robertexternbrink")

    license("GPL-3.0-or-later")

    version("master", branch="master")
    version("4.9.10", sha256="140b2af6cd6c510b3a058272640be9a9991710fb41c87e8ba519425c03dae25a")
    version("3.0.1", sha256="0a2a7d266fecdfa3ea4a454fd66833a54590e610f880c6a97644cdcfc2116191")
    version("3.0.0", sha256="c1f704f84b2007621c5f8ec7fd3b4cf96693f98fd25724ee8fe9c3dccdc7ab2a")

    version("2.12.16", sha256="a14b8912bfd15d982cfbe5f00deed37ca85fb6e38d3aa0c2dac23b4ecaab0984")
    version("2.12.14", sha256="61df71f368bbf21f865645534f63840fd48dbd2996d6d0188aa26d3b647fede0")
    version("2.12.12", sha256="5978daa806c616f9a1eea231bb613f0bc1037d7d2435ee5ca6b14fe88a2caa8c")
    version("2.12.10", sha256="92cf9cbb536e58a5929611fa40438cd9d7ea6880022cd3c5de0483fd15d3df0b")

    build_system(
        conditional("qmake", when="@:3,master"),
        conditional("cmake", when="@=4.9.10"),
        default="cmake",
    )

    variant(
        "poppler",
        default=True,
        description="Compile with Poppler library for internal pdf preview",
    )

    depends_on("c", type="build")  # generated
    depends_on("cxx", type="build")  # generated

    # Base dependencies
    depends_on("poppler+qt", when="build_system=qmake +poppler")
    # There is a known issue with QT 5.10
    # See https://github.com/texstudio-org/texstudio/wiki/Compiling
    depends_on("qt@4.4.4:5.9,5.11.0:", when="build_system=qmake")

    with when("build_system=cmake"):
        depends_on("cmake@3.15:", type="build")
        depends_on("pkgconfig", type="build")
        depends_on("qt@5.15+dbus+gui+tools")
        depends_on("hunspell@1.7")
        depends_on("zlib-api")
        depends_on("libx11", when="platform=linux")
        depends_on("poppler+cpp+qt", when="+poppler")

        patch("poppler-preview-option.patch")

    conflicts("target=aarch64:", when="@:2.12.22")

    def qmake_args(self):
        args = ["PREFIX={0}".format(self.prefix)]

        if self.spec.satisfies("+poppler"):
            args.append("INCLUDEPATH+={0}".format(self.spec["poppler"].prefix.include))
            args.append("LIBS+={0}".format(self.spec["poppler"].libs.search_flags))
        else:
            args.append("NO_POPPLER_PREVIEW=true")

        return args

    def cmake_args(self):
        return [
            self.define("QT_VERSION_MAJOR", 5),
            self.define("QUAZIP_QT_MAJOR_VERSION", 5),
            self.define("QUAZIP_FETCH_LIBS", False),
            self.define_from_variant("TEXSTUDIO_ENABLE_POPPLER", "poppler"),
        ]
