# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage
from spack_repo.builtin.build_systems.xorg import XorgPackage

from spack.package import *


class Xcompmgr(AutotoolsPackage, XorgPackage):
    """xcompmgr is a sample compositing manager for X servers supporting the
    XFIXES, DAMAGE, RENDER, and COMPOSITE extensions.  It enables basic
    eye-candy effects."""

    homepage = "https://gitlab.freedesktop.org/xorg/app/xcompmgr"

    maintainers("robertexternbrink")

    xorg_mirror_path = "app/xcompmgr-1.1.7.tar.gz"

    license("MIT")

    version("1.1.10", sha256="ae672bb6a0b162e5b36bb375cf04d309b8192261a6a9758bc0f2ac5a6327eaec")
    version("1.1.9", sha256="978294a31bf8decb90acae750c9630b986b78a98c3e0517bd63486a62fa10030")
    version("1.1.8", sha256="ba10933678a5665d06fa7096bd08f37316add8ed84aaacd7ba26a97e8f2e0498")
    version("1.1.7", sha256="ef4b23c370f99403bbd9b6227f8aa4edc3bc83fc6d57ee71f6f442397cef505a")

    depends_on("c", type="build")  # generated

    depends_on("libxcomposite")
    depends_on("libxfixes")
    depends_on("libxdamage")
    depends_on("libxrender")
    depends_on("libxext")

    depends_on("pkgconfig", type="build")
    depends_on("util-macros", type="build")
    depends_on("autoconf@2.70:", when="@=1.1.10", type="build")
    depends_on("automake", when="@=1.1.10", type="build")
    depends_on("libtool", when="@=1.1.10", type="build")

    patch(
        "https://gitlab.freedesktop.org/xorg/app/xcompmgr/-/commit/56da505d9c464fb2fb139c28c40d0001f240cf24.diff",
        sha256="132af1563b135ceb41d50fcc95d982d91ff58d7f27c68896e076d32821d4d662",
        when="@=1.1.10",
    )

    @property
    def force_autoreconf(self):
        return self.spec.satisfies("@=1.1.10")
