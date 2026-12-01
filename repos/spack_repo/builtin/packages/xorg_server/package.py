# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage
from spack_repo.builtin.build_systems.xorg import XorgPackage

from spack.package import *


class XorgServer(AutotoolsPackage, XorgPackage):
    """X.Org Server is the free and open source implementation of the display
    server for the X Window System stewarded by the X.Org Foundation."""

    homepage = "https://gitlab.freedesktop.org/xorg/xserver"

    maintainers("robertexternbrink")

    xorg_mirror_path = "xserver/xorg-server-1.18.99.901.tar.gz"

    license("MIT")

    version(
        "21.1.26",
        sha256="c8609f9cdafde14de7ec7cb406dac9507add1d536df8d3c3e3d3d9c1cd864066",
        url="https://xorg.freedesktop.org/archive/individual/xserver/xorg-server-21.1.26.tar.xz",
    )
    version(
        "1.18.99.902",
        sha256="fe5a312f7bdc6762c97f01b7a1d3c7a8691997255be6fbf7598c180abf384ea3",
        deprecated=True,
    )
    version(
        "1.18.99.901",
        sha256="c8425163b588de2ee7e5c8e65b0749f2710f55a7e02a8d1dc83b3630868ceb21",
        deprecated=True,
    )

    variant("glx", default=True, description="Build GLX extension")
    variant("dri", default=True, description="Build DRI, DRI2, DRI3 extensions")

    # glibc stopped declaring major()/minor() macros in <sys/types.h>
    # https://gitlab.freedesktop.org/xorg/xserver/-/commit/d732c36597fab2e9bc4f2aa72cf1110997697557
    patch("sysmacros.patch", when="@:1.18 ^glibc@2.25:")
    patch("libunwind-proc-info.patch", when="@21.1.26")

    depends_on("c", type="build")

    depends_on("pixman@0.27.2:")
    depends_on("font-util")
    depends_on("libxshmfence@1.1:")
    depends_on("libx11")

    depends_on("flex", type="build")
    depends_on("bison", type="build")
    depends_on("pkgconfig", type="build")
    depends_on("util-macros", type="build")
    depends_on("xtrans@1.3.5:")
    depends_on("libxkbfile")
    depends_on("libxfont2")
    depends_on("libxext")
    depends_on("libxdamage")
    depends_on("libxfixes")
    depends_on("libpciaccess")

    with when("@:1.19"):
        depends_on("libdrm@2.3.0:", when="+dri")
        depends_on("gl", when="+dri")
        depends_on("gl", when="+glx")
        depends_on("xf86driproto@2.1.0:", type="build", when="+dri")
        depends_on("dri2proto@2.8:", type="build", when="+dri")
        depends_on("dri3proto@1.0:", type="build", when="+dri")
        depends_on("glproto@1.4.17:", type="build", when="+dri")
        depends_on("glproto@1.4.17:", type="build", when="+glx")
        depends_on("fixesproto@5.0:", type="build")
        depends_on("damageproto@1.1:", type="build")
        depends_on("xcmiscproto@1.2.0:", type="build")
        depends_on("bigreqsproto@1.1.0:", type="build")
        depends_on("xproto@7.0.28:", type="build")
        depends_on("randrproto@1.5.0:", type="build")
        depends_on("renderproto@0.11:", type="build")
        depends_on("xextproto@7.2.99.901:", type="build")
        depends_on("inputproto@2.3:", type="build")
        depends_on("kbproto@1.0.3:", type="build")
        depends_on("fontsproto@2.1.3:", type="build")
        depends_on("videoproto", type="build")
        depends_on("compositeproto@0.4:", type="build")
        depends_on("recordproto@1.13.99.1:", type="build")
        depends_on("scrnsaverproto@1.1:", type="build")
        depends_on("resourceproto@1.2.0:", type="build")
        depends_on("presentproto@1.0:", type="build")
        depends_on("xineramaproto", type="build")
        depends_on("libepoxy")

    with when("@21:"):
        depends_on("xorgproto@2024.1:", type=("build", "link"))
        depends_on("libxcvt")
        depends_on("libxau")
        depends_on("libxdmcp")
        depends_on("libunwind", when="platform=linux")
        depends_on("libdrm@2.4.89:", when="+dri")
        # Mesa's DRI GLX backend provides the DRI headers and software driver.
        depends_on("mesa@:25.1+egl+glx", when="+glx")
        depends_on("openssl")
        depends_on("systemd@209:", when="platform=linux")
        depends_on("dbus@1:", when="platform=linux")
        depends_on("xkbcomp", type="run")
        depends_on("xkeyboard-config", type=("build", "run"))

    def patch(self):
        if self.spec.satisfies("@21:"):
            return
        # https://gitlab.freedesktop.org/xorg/xserver/-/merge_requests/292
        filter_file('LIBGL="gl >= 7.1.0"', 'LIBGL="gl >= 1.2"', "configure")
        filter_file('LIBGL="gl >= 9.2.0"', 'LIBGL="gl >= 1.2"', "configure")

    @when("@:1.19")
    def setup_build_environment(self, env: EnvironmentModifications) -> None:
        # https://gitlab.freedesktop.org/xorg/xserver/-/merge_requests/406
        env.set("CPPFLAGS", "-fcommon")

        env.set("GL_LIBS", self.spec["gl"].libs.ld_flags)
        env.set("GL_CFLAGS", self.spec["gl"].headers.cpp_flags)

    @when("@21:")
    def setup_build_environment(self, env: EnvironmentModifications) -> None:
        # Older split protocols from client libraries can shadow xorgproto.
        xorgproto = self.spec["xorgproto"].prefix
        env.prepend_path("PKG_CONFIG_PATH", xorgproto.share.pkgconfig)
        # When libbsd supplies -isystem, the compiler wrapper adds dependency
        # headers as system includes. Make the unified protocols explicit so
        # GCC does not resolve older RandR headers after deduplicating -I.
        env.append_flags("CPPFLAGS", f"-isystem {xorgproto.include}")

        if self.spec.satisfies("platform=linux"):
            # Mesa can expose LLVM's libunwind header through the wrapper.
            # Use the same GNU libunwind headers and library for backtraces.
            libunwind = self.spec["libunwind"].prefix
            env.set("LIBUNWIND_CFLAGS", f"-isystem {libunwind.include}")

    def configure_args(self):
        args = []

        if self.spec.satisfies("+glx ^[virtuals=gl] osmesa"):
            args.append("--enable-glx")
        else:
            args.append("--disable-glx")

        if self.spec.satisfies("+dri"):
            args.append("--disable-dri")  # dri requires libdri, not libdrm
            args.append("--enable-dri2")
            args.append("--enable-dri3")
            args.append("--enable-drm")
        else:
            args.append("--disable-dri")
            args.append("--disable-dri2")
            args.append("--disable-dri3")
            args.append("--disable-drm")

        if self.spec.satisfies("^[virtuals=gl] osmesa"):
            args.append("--enable-glx")
        else:
            args.append("--disable-glx")

        args.extend(["--disable-glamor"])  # Glamor for Xorg requires gbm >= 10.2.0

        return args

    @when("@21:")
    def configure_args(self):
        pkg_config = which("pkg-config", required=True)
        xkb_path = pkg_config("--variable=xkb_base", "xkeyboard-config", output=str).strip()
        return [
            *self.enable_or_disable("glx"),
            "--disable-dri",
            *self.enable_or_disable("dri2", variant="dri"),
            *self.enable_or_disable("dri3", variant="dri"),
            *self.enable_or_disable("libdrm", variant="dri"),
            "--disable-glamor",
            "--with-sha1=libcrypto",
            f"--with-xkb-path={xkb_path}",
            f"--with-xkb-output={self.prefix.var.lib.xkb}",
            f"--with-xkb-bin-directory={self.spec['xkbcomp'].prefix.bin}",
        ]
