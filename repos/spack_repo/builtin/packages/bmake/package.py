# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.generic import Package

from spack.package import *


class Bmake(Package):
    """Portable version of NetBSD make(1)."""

    homepage = "https://www.crufty.net/help/sjg/bmake.htm"
    url = "https://www.crufty.net/ftp/pub/sjg/bmake-20180512.tar.gz"

    maintainers("robertexternbrink")

    license("BSD-2-Clause")

    version("20260912", sha256="b6bd32964cbe451be2838822c9d200b7c7e76a2a5947c03feb71dc6bd72988bd")
    version("20230303", sha256="e8698724ac68c63f8e6682a93c3154c1d93dc6a9072f13c8cef07ece4ccd0ed6")
    version("20220330", sha256="4b46d95b6ae4b3311ba805ff7d5a19b9e37ac0e86880e296e2111f565b545092")
    version("20200710", sha256="6538fc4319ef79d178dca76d3b869f7aa93a9bb7b510df08a7d872c01a56b76c")
    version("20180512", sha256="ac3cd262065fcc20c1dec7c95f06306c8138b3e17025b949343a06a8980a5508")
    version("20171207", sha256="1703667e53a0498c0903b20612ebcbb41b886a94b238624cfeadd91a4111d39a")

    depends_on("c", type="build")  # generated
    depends_on("bc", type="build", when="@20230909:")
    depends_on("diffutils", type="build")
    depends_on("gmake", type="build")

    def patch(self):
        # Do not pre-roff cat pages
        filter_file(r"\bMANTARGET\s*\?", "MANTARGET", "mk/man.mk")
        # boot-strap hardcodes the directory it expects to be extracted to
        filter_file("GetDir /bmake", "GetDir " + self.stage.source_path, "boot-strap", string=True)

    def install(self, spec, prefix):
        sh = which("sh", required=True)
        sh("boot-strap", "op=configure")
        sh("boot-strap", "op=build")
        sh("boot-strap", "--prefix={0}".format(prefix), "op=install")
