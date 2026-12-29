# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)
from spack_repo.builtin.build_systems.autotools import AutotoolsPackage
from spack_repo.builtin.build_systems.sourceforge import SourceforgePackage

from spack.package import *


class Imlib2(AutotoolsPackage, SourceforgePackage):
    """
    Library that does image file loading and saving as well as rendering,
    manipulation, arbitrary polygon support
    """

    homepage = "https://sourceforge.net/projects/enlightenment/"
    sourceforge_mirror_path = "enlightenment/imlib2-1.5.1.tar.bz2"

    maintainers("TheQueasle")

    license("Imlib2")

    version("1.13.0", sha256="97c2ae4401f0a338d2990704a3b71af9a5a0468a8c5d387eb108f2ca1527f4ce")

    with default_args(deprecated=True):
        version("1.7.1", sha256="033a6a639dcbc8e03f65ff05e57068e7346d50ee2f2fff304bb9095a1b2bc407")
        version("1.7.0", sha256="1976ca3db48cbae79cd0fc737dabe39cc81494fc2560e1d22821e7dc9c22b37d")
        version("1.6.1", sha256="4d393a77e13da883c8ee2da3b029da3570210fe37d000c9ac33d9fce751b166d")
        version("1.6.0", sha256="cfc440ddfaed5fc85ba2572ad8d87a87cd77a5bffb33ebca882c42cefcd8691d")
    version("1.5.1", sha256="fa4e57452b8843f4a70f70fd435c746ae2ace813250f8c65f977db5d7914baae")

    depends_on("c", type="build")  # generated
    depends_on("cxx", when="@1.7.5:", type="build")

    depends_on("libtiff")
    depends_on("giflib")
    depends_on("bzip2")
    depends_on("freetype")
    depends_on("libxext")
    depends_on("libpng")
    depends_on("libid3tag")
    depends_on("libjpeg-turbo")
    depends_on("zlib-api", when="@1.12.4:")
    depends_on("pkgconfig", type="build")

    def url_for_version(self, version):
        if version >= Version("1.7.5"):
            return f"https://downloads.sourceforge.net/project/enlightenment/imlib2-src/{version}/imlib2-{version}.tar.gz"
        return super().url_for_version(version)

    def configure_args(self):
        if self.spec.satisfies("@1.7.2: %libid3tag@:0.15"):
            id3tag = self.spec["libid3tag"]
            return [
                f"ID3_CFLAGS={id3tag.headers.include_flags}",
                f"ID3_LIBS={id3tag.libs.ld_flags}",
            ]
        return []
