# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage
from spack_repo.builtin.build_systems.sourceforge import SourceforgePackage

from spack.package import *


class Optipng(AutotoolsPackage, SourceforgePackage):
    """
    OptiPNG is a PNG optimizer that recompresses image files to a smaller
    size, without losing any information. This program also converts external
    formats (BMP, GIF, PNM and TIFF) to optimized PNG, and performs PNG
    integrity checks and corrections.
    """

    homepage = "https://optipng.sourceforge.net/"

    maintainers("robertexternbrink")

    sourceforge_mirror_path = "optipng/optipng-0.7.7.tar.gz"

    license("Zlib")

    version(
        "7.9.1",
        sha256="c2579be58c2c66dae9d63154edcb3d427fef64cb00ec0aff079c9d156ec46f29",
        url="https://downloads.sourceforge.net/project/optipng/OptiPNG/optipng-7.9.1/optipng-7.9.1.tar.gz",
    )
    version("0.7.8", sha256="25a3bd68481f21502ccaa0f4c13f84dcf6b20338e4c4e8c51f2cefbd8513398c")

    depends_on("c", type="build")  # generated
    depends_on("cxx", type="build")  # generated

    # See https://github.com/imagemin/optipng-bin/issues/97
    patch("for_aarch64_0.7.8.patch", when="@0.7.8:")
