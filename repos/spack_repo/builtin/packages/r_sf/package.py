# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.r import RPackage

from spack.package import *


class RSf(RPackage):
    """Simple Features for R.

    Support for simple features, a standardized way to encode spatial vector
    data. Binds to 'GDAL' for reading and writing data, to 'GEOS' for
    geometrical operations, and to 'PROJ' for projection conversions and datum
    transformations. Optionally uses the 's2' package for spherical geometry
    operations on geographic coordinates."""

    cran = "sf"

    maintainers("robertexternbrink")

    license("GPL-2.0-only OR MIT")

    version("1.1-3", sha256="58b6ac4fc001ca03d358c1c227f86a52a18822e52abb56a25b548b2f8b74cd59")
    version("1.1-0", sha256="7ce76026eb51c789c123639901ad655273fedea29be508e3afd35000a122da25")
    version("1.0-23", sha256="4a44abad6e94b648b8a31269fa5a5ff862f69a9dfcdd60b8958a5b9ee3bddceb")
    version("1.0-16", sha256="e96e191011cdf2a073c773bdfc50ffd4a5d80f1da0ba1aa05db8015da45a9987")
    version("1.0-12", sha256="3778ebf58d824b1dfa6297ca8363714d5d85eda04c55ab2bf39597cac1d91287")
    version("1.0-9", sha256="85c0c71a0a64750281e79aa96e36d13e6285927008b2d37d699e52aba7d8013b")
    version("1.0-8", sha256="3ddc7090e79d6b5e3fad69e01254677ab5ec86a0b25e7e73493c8eac0ea98732")
    version("1.0-7", sha256="d0731fab9438d73a55af7232f0474b36f4b2a4e6d66adaa141632f4a60265453")
    version("1.0-5", sha256="290c28fa5ea777d555e70962c59079c134f02f7bdf60259a72eea79a064a1ac4")
    version("0.9-7", sha256="4acac2f78badf9d252da5bf377975f984927c14a56a72d9f83d285c0adadae9c")
    version("0.7-7", sha256="d1780cb46a285b30c7cc41cae30af523fbc883733344e53f7291e2d045e150a4")
    version("0.7-5", sha256="53ed0567f502216a116c4848f5a9262ca232810f82642df7b98e0541a2524868")

    depends_on("c", type="build")
    depends_on("cxx", type="build")

    depends_on("r@3.3.0:", type=("build", "run"))
    depends_on("r@4.1.0:", type=("build", "run"), when="@1.1-1:")
    depends_on("r-classint@0.2-1:", type=("build", "run"))
    depends_on("r-classint@0.4-1:", type=("build", "run"), when="@0.9-7:")
    depends_on("r-dbi@0.8:", type=("build", "run"))
    depends_on("r-magrittr", type=("build", "run"))
    depends_on("r-rcpp@0.12.18:", type=("build", "run"))
    depends_on("r-s2@1.0.7:", type=("build", "run"), when="@1.0-5:")
    depends_on("r-s2@1.1.0:", type=("build", "run"), when="@1.0-9:")
    depends_on("r-units", type=("build", "run"))
    depends_on("r-units@0.6-0:", type=("build", "run"), when="@1.0-5:")
    depends_on("r-units@0.7-0:", type=("build", "run"), when="@1.0-8:")
    depends_on("gdal@2.0.1:")
    depends_on("geos@3.4.0:")
    depends_on("proj@4.8.0:5", when="@:0.7-3")
    depends_on("proj@4.8.0:6", when="@0.7-4:0.7-7")
    depends_on("proj@4.8.0:")
    depends_on("sqlite", when="@0.9-7:")
