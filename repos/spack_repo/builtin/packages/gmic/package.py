# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.makefile import MakefilePackage

from spack.package import *


class Gmic(MakefilePackage):
    """G'MIC is an open-source framework for digital image processing.
    G'MIC is a full-featured open-source framework for digital image
    processing, distributed under the CeCILL free software licenses (LGPL-like
    and/or GPL-compatible). It provides several user interfaces to convert /
    process / visualize generic image datasets, ranging from 1D scalar signals
    to 3D+t sequences of multi-spectral volumetric images, hence including 2D
    color images."""

    homepage = "https://gmic.eu/"
    git = "https://github.com/GreycLab/gmic.git"

    maintainers("robertexternbrink")

    license("CECILL-2.1")

    version("develop", branch="master")
    version(
        "4.0.8",
        sha256="de30b742c2c69526732ace3a413d4e81fc08d9cf770c3a7b197298b6ab830b0f",
        url="https://github.com/GreycLab/gmic/releases/download/v.4.0.8/gmic_4.0.8.tar.gz",
    )
    version("3.1.6", tag="v.3.1.6")

    with when("@=4.0.8"):
        depends_on("cxx", type="build")
        depends_on("binutils", type="build")
        depends_on("gmake", type="build")
        depends_on("pkgconfig", type="build")
        depends_on("fftw@3: precision=double")
        depends_on("libwebp", when="platform=linux")
        depends_on("llvm-openmp", when="platform=linux %clang")

    depends_on("curl")
    depends_on("fftw")
    depends_on("libjpeg")
    depends_on("libtiff")
    depends_on("libxau")
    depends_on("libxcb")
    depends_on("libpng")
    depends_on("openexr")
    depends_on("opencv", when="@:4.0.7,develop")
    depends_on("zlib-api")
    depends_on("zstd")
    depends_on("libx11")

    @when("@=4.0.8 platform=linux")
    def patch(self):
        # Use the compiler wrapper's install RPATH for the shared CLI and library.
        filter_file(r" -Wl,-rpath,\.", "", "src/Makefile")

    def build(self, spec, prefix):
        if spec.satisfies("@=4.0.8 platform=linux"):
            make("cli_shared", f"PREFIX={prefix}")
        else:
            make("cli")

    def install(self, spec, prefix):
        if spec.satisfies("@=4.0.8"):
            make(
                "install",
                f"PREFIX={prefix}",
                f"PLUGIN={join_path(prefix.lib, 'gimp')}",
                f"BASH_COMPLETIONSDIR={join_path(prefix.share, 'bash-completion', 'completions')}",
            )
        else:
            make("install PREFIX='' USR='' DESTDIR={0}".format(self.prefix))
