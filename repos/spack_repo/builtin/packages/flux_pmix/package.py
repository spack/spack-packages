# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

import os

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class FluxPmix(AutotoolsPackage):
    """A flux shell plugin to bootstrap openmpi v5+"""

    homepage = "https://github.com/flux-framework/flux-pmix"
    url = "https://github.com/flux-framework/flux-pmix/releases/download/v0.1.0/flux-pmix-0.1.0.tar.gz"
    git = "https://github.com/flux-framework/flux-pmix.git"
    get_full_repo = True

    maintainers("grondo")

    license("LGPL-3.0-only")

    version("main", branch="main")
    version("0.9.0", sha256="7beeab7fb3b1f9d883cfa4dabdfae02474a6eab775dd58c8d3b1f7124c8aa62f")
    version("0.8.0", sha256="b8aac606b91f141e68bd1cc086cb0fecb1e318f1e92d5c4aa7402847f4beceb2")
    version("0.7.1", sha256="0530d203370b13b63263ee48ecc829ab6bddadabf4e66ea470983f6f530a410f")
    version("0.7.0", sha256="0ad9fa0d76e8ffeaa4aa45bd39760b623219e8d3d2a66eb62e8832c2f7e3f47b")
    version("0.6.0", sha256="31f9d9b99f8a75c05e2fd183a35998f104d8e80bd819c57252aca477be0d4c6e")
    version("0.5.0", sha256="f382800b1a342df0268146ea7ce33011299bf0c69a46ac8a52e87de6026c9322")
    version("0.4.0", sha256="f7f58891fc9d9a97a0399b3ab186f2cae30a75806ba0b4d4c1307f07b3f6d1bc")
    with default_args(deprecated=True):
        version("0.3.0", sha256="88edb2afaeb6058b56ff915105a36972acc0d83204cff7f4a4d2f65a5dee9d34")
        version("0.2.0", sha256="d09f1fe6ffe54f83be4677e1e727640521d8110090515d94013eba0f58216934")

    variant("docs", default=False, when="@0.8.0:", description="Build flux-pmix manpages and docs")

    depends_on("hwloc@2:", when="@0.9.0:")
    depends_on("jansson@2.10:")
    depends_on("pmix@3.2.3:")
    depends_on("pmix@4:", when="@:0.2.0")
    depends_on("openmpi@3:", when="@:0.2.0")
    depends_on("libzmq@4.0.4:", when="@:0.2.0")
    depends_on("czmq@3:", when="@:0.2.0")

    with default_args(type=("build", "link", "run")):
        depends_on("flux-core@0.30.0:")
        depends_on("flux-core@0.49.0:", when="@0.3.0:")
        depends_on("flux-core@0.91.0:", when="@0.10.0:")

    with default_args(type="build"):
        depends_on("c")
        depends_on("pkgconfig")

        # Need autotools when building on master or from a git ref:
        depends_on("autoconf")
        depends_on("automake")
        depends_on("libtool")

        with when("+docs"):
            depends_on("py-docutils@0.11.0:")
            depends_on("py-sphinx@1.6.7:")
            depends_on("py-sphinx-rtd-theme")

    with default_args(type="test"):
        depends_on("openmpi@3:", when="@:0.6.0")
        depends_on("lua")
        depends_on("which")

    def autoreconf(self, spec, prefix):
        if not os.path.exists(self.configure_abs_path):
            with working_dir(self.configure_directory):
                Executable("./autogen.sh")()

    def configure_args(self):
        args = []
        if self.spec.satisfies("@0.7.0:"):
            args += ["--without-openmpi"]
        args += self.enable_or_disable("docs")
        return args

    @run_after("install")
    def add_pluginpath(self):
        spec = self.spec
        pluginpath = join_path(self.prefix.lib, "flux/shell/plugins/pmix.so")
        if spec.satisfies("@:0.3.0"):
            rcfile = join_path(self.prefix.etc, "flux/shell/lua.d/mpi/openmpi@5.lua")
            filter_file(r"pmix/pmix.so", pluginpath)
        else:
            rcdir = join_path(self.prefix.etc, "flux/shell/lua.d")
            rcfile = join_path(rcdir, "pmix.lua")
            mkdirp(rcdir)
            with open(rcfile, "w") as fp:
                fp.write('plugin.load("' + pluginpath + '")')

    def setup_run_environment(self, env: EnvironmentModifications) -> None:
        spec = self.spec
        env.set("FLUX_PMI_CLIENT_METHODS", "simple pmix libpmi2 libpmi single")
        env.prepend_path("FLUX_SHELL_RC_PATH", join_path(self.prefix.etc, "flux/shell/lua.d"))
        if spec.satisfies("@0.3.0:"):
            env.prepend_path(
                "FLUX_PMI_CLIENT_SEARCHPATH", join_path(self.prefix.lib, "flux/upmi/plugins")
            )
