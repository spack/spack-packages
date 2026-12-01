# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Davix(CMakePackage):
    """High-performance file management over WebDAV/HTTP."""

    homepage = "https://davix.web.cern.ch/davix/docs/devel/index.html"
    url = "https://github.com/cern-fts/davix/releases/download/R_0_8_7/davix-0.8.7.tar.gz"

    maintainers("gartung", "greenc-FNAL", "marcmengel", "vitodb")

    license("LGPL-2.1-or-later")

    version("0.9.0", sha256="cf68461550fcd8fd88320658a42c55c7e7f6653e2be1461dfa95013adc56cced")
    version("0.8.10", sha256="66aa9adadee6ff2bae14caba731597ba7a7cd158763d9d80a9cfe395afc17403")
    version("0.8.9", sha256="0dc7e3702500fc4a88e037ababf096e8c1cad2532c34e08add043d4dc84283f6")
    version("0.8.8", sha256="7ff139babf39030dd9984ad5ff8cd5da1ced2963f53f04efc387101840ff3458")
    version("0.8.7", sha256="78c24e14edd7e4e560392d67147ec8658c2aa0d3640415bdf6bc513afcf695e6")
    version("0.8.6", sha256="7383b6f6595c77a9dc8c03c5483c67dc32bd6d23751e956cf9c174768e7eeb5b")
    version("0.8.5", sha256="f9ce21bcc2ed248f7825059d17577876616258c35177d74fad8f854a818a87f9")
    version("0.8.4", sha256="519d56f746e86ea3fd615bc49e559b520df07e051e1ca3d8c092067958f3b2b7")
    version("0.8.3", sha256="7e30b5541e08d32dbf5ae03c6bcabeaec063aec10a6647787822227b4541ae3e")
    version("0.8.2", sha256="8817a24c23f1309b9de233b9a882455f457c42edc2a649dc70fe2524cf76d94c")
    version(
        "0.8.1",
        sha256="582e407a8192265f81d88870bfc99bf63effa1ba49913b4837aeafa4251134a6",
        url="https://github.com/cern-fts/davix/releases/download/R_0_8_1-1/davix-0.8.1.tar.gz",
    )
    version(
        "0.8.0",
        sha256="215f6d5e5ac172164bf0fd18f2e536c610784960152736b8859215bf30bc539a",
        url="https://github.com/cern-fts/davix/releases/download/R_0_8_0-1/davix-0.8.0.tar.gz",
    )
    version("0.7.6", sha256="a2e7fdff29f7ba247a3bcdb08ab1db6d6ed745de2d3971b46526986caf360673")
    version("0.7.5", sha256="d920ca976846875d83af4dc50c99280bb3741fcf8351d5733453e70fa5fe6fc8")

    variant(
        "cxxstd",
        default="11",
        values=("11", "14", "17"),
        multi=False,
        description="Use the specified C++ standard when building.",
        when="@:0.8",
    )

    depends_on("c", type="build")
    depends_on("cxx", type="build")

    depends_on("pkgconfig", type="build")
    # 0.9 runs genversion.py during the build and requires C++17 itself
    depends_on("cmake@3.16:", type="build", when="@0.9:")
    depends_on("python", type="build", when="@0.9:")
    depends_on("libxml2")
    depends_on("uuid")
    depends_on("openssl")
    # The bundled libneon does not build with openssl@4
    depends_on("openssl@:3", when="@:0.9.0")
    depends_on("curl", when="@0.8.1:")
    depends_on("rapidjson", when="@0.8.7:0.8")
    depends_on("nlohmann-json", when="@0.9:")

    depends_on("googletest", type="test", when="@0.8.8:")

    variant("thirdparty", default=False, description="Build vendored libraries")
    depends_on("gsoap", when="+thirdparty")

    # soapcpp2 -v (lowercase) reads from stdin instead of exiting; use -V (uppercase)
    # which prints the version string and exits immediately.
    patch("fix-gsoap-version-detection.patch", when="+thirdparty")

    def url_for_version(self, version):
        return f"https://github.com/cern-fts/davix/releases/download/R_{version.underscored}/davix-{version}.tar.gz"

    def cmake_args(self):
        args = [
            self.define_from_variant("ENABLE_THIRD_PARTY_COPY", variant="thirdparty"),
            self.define("DAVIX_TESTS", self.run_tests),
            # Disable the use of embedded packages; use Spack to fetch them instead
            self.define("EMBEDDED_LIBCURL", False),
            self.define("EMBEDDED_RAPIDJSON", False),
            self.define("CMAKE_MACOSX_RPATH", self.spec.satisfies("platform=darwin")),
        ]
        if self.spec.satisfies("@:0.8"):
            args.append(self.define_from_variant("CMAKE_CXX_STANDARD", variant="cxxstd"))
        return args
