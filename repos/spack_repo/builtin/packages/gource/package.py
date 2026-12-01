# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage
from spack_repo.builtin.packages.boost.package import Boost

from spack.package import *


class Gource(AutotoolsPackage):
    """Software version control visualization."""

    homepage = "https://gource.io"
    url = "https://github.com/acaudwell/Gource/releases/download/gource-0.44/gource-0.44.tar.gz"

    maintainers("robertexternbrink")

    license("GPL-3.0")

    version("0.56", sha256="332d89b9a979b17417fbce0edd72b19914f1409fd126a13d11787d0e15dc0d79")
    version("0.44", sha256="2604ca4442305ffdc5bb1a7bac07e223d59c846f93567be067e8dfe2f42f097c")

    depends_on("c", type="build")
    depends_on("cxx", type="build")  # generated

    depends_on("automake", type="build")
    depends_on("autoconf", type="build")
    depends_on("libtool", type="build")
    depends_on("glm", type="build")
    depends_on("pkgconfig", type="build")

    depends_on("freetype@2.0:")
    depends_on("pcre", when="@:0.51")
    depends_on("pcre2", when="@0.52:")
    depends_on("boost@1.46:+filesystem+system", when="@:0.55")
    depends_on("boost@1.69:+filesystem", when="@0.56:")

    # TODO: replace this with an explicit list of components of Boost,
    # for instance depends_on('boost +filesystem')
    # See https://github.com/spack/spack/pull/22303 for reference
    depends_on(Boost.with_default_variants)
    depends_on("glew")
    depends_on("jpeg")
    depends_on("libpng")
    depends_on("gl")
    depends_on("glu")
    depends_on("sdl2")
    depends_on("sdl2-image")

    parallel = False
    force_autoreconf = True

    def setup_build_environment(self, env):
        env.append_flags("CPPFLAGS", f"-I{self.spec['glm'].prefix.include}")

    def configure_args(self):
        args = [
            "--disable-dependency-tracking",
            "--with-boost=%s" % self.spec["boost"].prefix,
        ]
        if self.spec.satisfies("@:0.44"):
            args.append("--without-x")
        return args
