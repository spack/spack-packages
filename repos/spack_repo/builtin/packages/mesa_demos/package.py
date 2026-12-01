# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)
from spack_repo.builtin.build_systems.autotools import AutotoolsPackage
from spack_repo.builtin.build_systems.meson import MesonPackage

from spack.package import *


class MesaDemos(MesonPackage, AutotoolsPackage):
    """This package provides some demo applications for testing Mesa."""

    homepage = "https://www.mesa3d.org"
    url = "https://gitlab.freedesktop.org/mesa/demos/-/archive/mesa-demos-8.4.0/demos-mesa-demos-8.4.0.tar.gz"

    maintainers("robertexternbrink")

    license("custom")

    build_system(
        conditional("autotools", when="@:8"), conditional("meson", when="@9:"), default="meson"
    )

    version(
        "9.0.0",
        sha256="3046a3d26a7b051af7ebdd257a5f23bfeb160cad6ed952329cdff1e9f1ed496b",
        url="https://archive.mesa3d.org/demos/mesa-demos-9.0.0.tar.xz",
    )
    version("8.4.0", sha256="e9d235e6dad69d6b00877bf07e6d1859e368c0873e5401ec68a6ddb43375e900")
    version("8.3.0", sha256="9bc1b37f4fc7bfc3f818f2d3851ffde28e8167ef11dca87f4781e9ef6206901f")
    version("8.2.0", sha256="5a9f71b815d968d0c3b77edfcc3782d0211f8520b00da9e554ccfed80c8889f6")
    version("8.1.0", sha256="cc5826105355830208c90047fc38c5b09fa3ab0045366e7e859104935b00b76d")

    depends_on("c", type="build")  # generated
    depends_on("cxx", type="build")  # generated

    depends_on("pkgconfig", type="build")

    with when("build_system=autotools"):
        depends_on("autoconf", type="build")
        depends_on("automake", type="build")
        depends_on("libtool", type="build")
        depends_on("m4", type="build")
        depends_on("glew@1.5.4:")
        # OSMesa demos don't actually use glut.
        patch("osmesa-glut.patch")

    depends_on("meson@0.59:", when="build_system=meson", type="build")

    depends_on("gl")
    depends_on("libx11", when="^[virtuals=gl] glx")
    depends_on("libxext", when="^[virtuals=gl] glx")

    depends_on("glu")

    @when("@=9.0.0")
    def patch(self):
        # Some OpenGL providers expose GLX through libGL without a separate glx.pc.
        filter_file(
            "if not dep_glx.found() and host_machine.system() == 'darwin'",
            "if not dep_glx.found() and dep_x11.found()",
            "meson.build",
            string=True,
        )
        filter_file(
            "if cc.check_header('GL/glx.h', dependencies: dep_x11)",
            "if cc.has_function('glXChooseVisual', prefix: '#include <GL/glx.h>', "
            "dependencies: [dep_gl, dep_x11])",
            "meson.build",
            string=True,
        )

    def meson_args(self):
        x11 = self.spec.satisfies("^[virtuals=gl] glx")
        osmesa = self.spec.satisfies("^[virtuals=gl] osmesa")
        return [
            "-Degl=disabled",
            "-Dgles1=disabled",
            "-Dgles2=disabled",
            "-Dglut=disabled",
            "-Dlibdrm=disabled",
            "-Dvulkan=disabled",
            "-Dwayland=disabled",
            f"-Dx11={'enabled' if x11 else 'disabled'}",
            f"-Dosmesa={'enabled' if osmesa else 'disabled'}",
            "-Dwith-system-data-files=true",
        ]

    def configure_args(self):
        spec = self.spec
        args = [
            "--disable-egl",
            "--disable-gles1",
            "--disable-gles2",
            "--disable-vg",
            "--disable-libdrm",
            "--disable-wayland",
            "--disable-gbm",
            "--disable-freetype2",
            "--disable-rbug",
            "--without-glut",
        ]
        if spec.satisfies("^[virtuals=gl] glx"):
            args.append("--enable-x11")
        else:
            args.append("--disable-x11")
        if spec.satisfies("^[virtuals=gl] osmesa"):
            args.append("--enable-osmesa")
        else:
            args.append("--disable-osmesa")

        return args
