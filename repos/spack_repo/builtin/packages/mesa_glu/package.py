# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)
from spack_repo.builtin.build_systems.autotools import AutotoolsPackage
from spack_repo.builtin.build_systems.meson import MesonPackage

from spack.package import *


class MesaGlu(AutotoolsPackage, MesonPackage):
    """This package provides the Mesa OpenGL Utility library."""

    homepage = "https://www.mesa3d.org"
    url = "https://archive.mesa3d.org/glu/glu-9.0.0.tar.gz"

    maintainers("robertexternbrink")

    version(
        "9.0.3",
        sha256="bd43fe12f374b1192eb15fe20e45ff456b9bc26ab57f0eee919f96ca0f8a330f",
        url="https://archive.mesa3d.org/glu/glu-9.0.3.tar.xz",
    )
    version("9.0.2", sha256="24effdfb952453cc00e275e1c82ca9787506aba0282145fff054498e60e19a65")
    version("9.0.1", sha256="f6f484cfcd51e489afe88031afdea1e173aa652697e4c19ddbcb8260579a10f7")
    version("9.0.0", sha256="4387476a1933f36fec1531178ea204057bbeb04cc2d8396c9ea32720a1f7e264")

    build_system(
        conditional("autotools", when="@:9.0.2"),
        conditional("meson", when="@9.0.3:"),
        default="meson",
    )

    depends_on("c", type="build")  # generated
    depends_on("cxx", type="build")  # generated
    depends_on("meson@0.52:", when="build_system=meson", type="build")

    depends_on("gl@3:")
    provides("glu@1.3")

    # When using -std=c++17, using register long will throw an error. This
    # patch switches all instances of register long to long to fix this.
    patch("register-long.patch", when="@:9.0.2")

    def setup_dependent_build_environment(
        self, env: EnvironmentModifications, dependent_spec: Spec
    ):
        env.prepend_path("OpenGL_ROOT", self.prefix)

    def configure_args(self):
        args = ["--disable-libglvnd"]

        if self.spec.satisfies("^[virtuals=gl] osmesa"):
            args.append("--enable-osmesa")
        else:
            args.append("--disable-osmesa")

        return args

    def meson_args(self):
        provider = "osmesa" if self.spec.satisfies("^[virtuals=gl] osmesa") else "gl"
        return [f"-Dgl_provider={provider}"]

    @property
    def libs(self):
        return find_libraries("libGLU", self.prefix, recursive=True)
