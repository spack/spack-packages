# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage
from spack_repo.builtin.build_systems.meson import MesonPackage

from spack.package import *


class Openslide(AutotoolsPackage, MesonPackage):
    """OpenSlide reads whole slide image files."""

    homepage = "https://openslide.org/"
    url = "https://github.com/openslide/openslide/releases/download/v3.4.1/openslide-3.4.1.tar.xz"

    maintainers("ChristopherChristofi")

    license("LGPL-2.1-only")

    version("4.0.1", sha256="df82f6b264f98d11eeb80d85bbb10c7935fcd69c7abae1d610ce49b9a0437faf")
    version(
        "4.0.0",
        sha256="cc227c44316abb65fb28f1c967706eb7254f91dbfab31e9ae6a48db6cf4ae562",
        deprecated=True,
    )
    version(
        "3.4.1",
        sha256="9938034dba7f48fadc90a2cdf8cfe94c5613b04098d1348a5ff19da95b990564",
        deprecated=True,
    )

    build_system(
        conditional("meson", when="@4:"), conditional("autotools", when="@3.4.1"), default="meson"
    )

    depends_on("c", type="build")
    depends_on("pkgconfig", type="build")

    with when("build_system=meson"):
        depends_on("meson@0.53:", type="build")
        depends_on("meson@0.55:", when="@4.0.1:", type="build")

    depends_on("cairo+pdf@1.2:")
    depends_on("gdk-pixbuf", when="@:4.0.0")
    depends_on("jpeg")
    depends_on("libpng")
    depends_on("libtiff@4.0:")
    depends_on("libxml2")
    depends_on("openjpeg@1,2.1:")
    depends_on("zlib-api")

    with when("@4:"):
        depends_on("libdicom")
        depends_on("glib@2.56:")
        depends_on("sqlite@3.14:")

    with when("@4.0.1:"):
        depends_on("libdicom@1.3:")
        depends_on("zstd")
        conflicts("^libjpeg@:9b", msg="OpenSlide requires jpeg_mem_src")

    with when("@3.4.1"):
        depends_on("glib@2.16:")
        depends_on("sqlite@3.6:")
