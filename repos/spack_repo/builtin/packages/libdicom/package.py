# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.meson import MesonPackage

from spack.package import *


class Libdicom(MesonPackage):
    """libdicom is a C library and a set of command-line tools for reading DICOM WSI files."""

    homepage = "https://github.com/ImagingDataCommons/libdicom"
    url = "https://github.com/ImagingDataCommons/libdicom/archive/refs/tags/v1.0.5.tar.gz"

    license("MIT")

    version("1.3.0", sha256="c753179bc41f4efede3a56f4fab33bc1997bdc9c11036f8b75c4700f20b06524")
    version(
        "1.1.0",
        sha256="a0ab640e050f373bc5a3e1ec99bee7d5b488652340855223a73002181b094ae8",
        deprecated=True,
    )
    version(
        "1.0.5",
        sha256="ebf5f7c0d1a0f802c1801f2f762537f014f2a431be3e063142f6ed3c96878abb",
        deprecated=True,
    )

    depends_on("c", type="build")  # generated

    depends_on("meson@0.50:", type="build")
    depends_on("meson@0.55:", when="@1.2.1:", type="build")
    depends_on("ninja", type="build")
    depends_on("pkgconfig", type="build")
    depends_on("cmake", type="build")
    depends_on("uthash")
    depends_on("check@0.9.6:", type=("build", "test"))

    def meson_args(self):
        return ["-Dwrap_mode=nofallback"]
