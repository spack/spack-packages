# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

import os

from spack_repo.builtin.build_systems.autotools import AutotoolsBuilder, AutotoolsPackage
from spack_repo.builtin.build_systems.cmake import CMakeBuilder, CMakePackage, generator

from spack.package import *


class FluxSched(CMakePackage, AutotoolsPackage):
    """A scheduler for flux-core"""

    homepage = "https://github.com/flux-framework/flux-sched"
    url = "https://github.com/flux-framework/flux-sched/releases/download/v0.5.0/flux-sched-0.5.0.tar.gz"
    git = "https://github.com/flux-framework/flux-sched.git"
    tags = ["radiuss", "e4s"]
    get_full_repo = True

    maintainers("grondo")

    license("LGPL-3.0-only")

    version("master", branch="master")
    version("0.58.0", sha256="a94604be83c4911e0f5ab55970661bb4c82f307554b242b2b3ba5a581a4c9f8b")
    version("0.57.0", sha256="d2f91e108554200f51e8972c4cf100efb27289a0ec55ee6f21cab1df48daa647")
    version("0.56.0", sha256="c6f7fb322fb0f27399f4f7ae190fdbccaffd101b92002ace45f0c6da39d89c18")
    version("0.55.0", sha256="28fdc059b1750438481c551d07f011d7c85ada4395e0e244d06dc07f8bd3f89b")
    version("0.54.0", sha256="de8edcc3b3cb637939bd0fe7b25870fae2bcb0326629e2e3ad4efcb9da77b96a")
    version("0.53.0", sha256="21726fcaf589cbc2f13b3339e04f668a197e2642d1a8484e5c45819864cc712d")
    version("0.52.0", sha256="dde25922e387a23654b04e731c5916a922ce5369911b253bcc2e825a52fe0f01")
    version("0.51.0", sha256="e4241ae45cd8f22ad2b45adb766567d52a5990d8145c1e70157b52b547bfd0d8")
    version("0.50.0", sha256="f1f434f9a89cff676a56d24c46876393b8a1d4e341748467ed710ce33a103e77")
    version("0.49.0", sha256="02f701d728f20d8d97d8f42f7992da342d7380ba793853c3d30ce8c5bcd4bc39")
    version("0.48.0", sha256="8f8de89e445303e07b27912d4044862a8594d46b68d20dbb28b1e20bef198efe")
    version("0.47.0", sha256="80194e5c23e7ef5f4bf6cb1c9f63f949f979e9f58c7976e5453c31f244d3fd6a")
    version("0.46.0", sha256="117a2c9cd01a4fef372a546c53ea9b4d5fe2b9490b33c0816fcac556675eda0b")
    version("0.45.0", sha256="2190858b687bf576c5e0ac409f678a67bc00c449a9f05e1f2b2284ae275a227f")
    version("0.44.0", sha256="a2b71a0c5fb51a89d32cff9eca2fc7c275a7a1a81746bea8d00b4c1868af366e")
    version("0.43.0", sha256="0d9f6b88f99270fa84094b144a35bd6075adf92b9ec5c7f7f60fceffa668c996")
    version("0.42.2", sha256="3a4a513c6539f2927e7a544f431e97456e50c71b63f8744d31e0dee3dc7fcc2e")
    version("0.41.0", sha256="c89baf72867031847748c157aa99f3b36755f2801df917aae66010d2112e10fe")
    version("0.40.0", sha256="1484befcf8628b0af7833bf550d0bb3864db32b70f2c1bb363c35e30ada1ecc5")
    version("0.39.0", sha256="7e87029f8ad17b9286096e4e2d44982b5d6634908aefde3282497bdd3f44f2f8")
    with default_args(deprecated=True):
        version(
            "0.42.1", sha256="ab56b257e4918ad7e26ef6a375d0ea500a4929bf6633937f0c11c06e21db56b9"
        )
        version(
            "0.38.0", sha256="0cb3efbd490256b28df580bb14f8e89c02084a9126e0b1754d6334a99ecfa969"
        )
        version(
            "0.37.0", sha256="b354d451183fcb8455e6a61d31e18c7f4af13e16a86b71216738f0991a7bcd50"
        )
        version(
            "0.36.1", sha256="0ee37ed364912f3f5a48ed5b5f5f21cb86cda43ff357486695b9454c217ad8b8"
        )
        version(
            "0.36.0", sha256="c20814eae65b6eb9f2c919dbcc216dd4b87f038a341cf99510cca88d43631c41"
        )
        version(
            "0.35.0", sha256="38fde51464f4e34ecbd1e4fbbf00267f96b639db5987257a7ad07f811e2f09d2"
        )
        version(
            "0.34.0", sha256="10c03d78fa2302de7ddf9599ea59fb7a2dc7ccf6f526fd9fbfc9e3ff6ba39713"
        )
        version(
            "0.33.1", sha256="d0a1e504226d69fa8a247e9090d94ccc5e5f5fb028aab805f9cd95379bd8b1b3"
        )
        version(
            "0.33.0", sha256="d2e97121aed29bb1c6bfac602d890edb2f0a18d5303205b266a33c66fff1d61c"
        )
        version(
            "0.32.0", sha256="f0b88881f0154057de3dd5485a3e1cfc0b9b64c98052bda7d5fed7c05b5e02f3"
        )
        version(
            "0.31.0", sha256="4440156b7f2d43e3db2cbfa0dbc43671074c397525f6b97e3748c3d96a035cdb"
        )
        version(
            "0.30.0", sha256="1ccb2e53f4caede0233f19b2707e868f0cee9d2c957a06f97c22936ba9a43552"
        )
        version(
            "0.29.0", sha256="b93b18788e677535aa8ef945cdbeeced6d1408a4d16cb4a816ead53f31dd78d2"
        )
        version(
            "0.28.0", sha256="9431c671bed5d76fd95b4a4a7f36224d4bf76f416a2a1a5c4908f3ca790d434d"
        )
        version(
            "0.27.0", sha256="1e131924440c904fa0c925b7aa14c47b97f4e67b43af7efd2ebc0ef7ce90eb7c"
        )
        version(
            "0.26.0", sha256="184faec800cf45952ef79bda113f710bf91a05be584034d36a3234627d4a54c7"
        )
        version(
            "0.25.0", sha256="a984b238d8b6968ef51f1948a550bf57887bf3da8002dcd1734ce26afc4bff07"
        )
        version(
            "0.24.0", sha256="e104eb740e94f26a6a690f1c299bbe643f88751cc14a2596f0779a19cfeb5e6f"
        )
        version(
            "0.23.0", sha256="159b62cc4d25ef3d5da5338511ff38449a893d8adca13383cda7b322295acc1c"
        )
        version(
            "0.22.0", sha256="33cab21b667eeccd5665c5f139293b7b3e17cd3847e5fb2633c0dbacb33c611f"
        )
        version(
            "0.21.1", sha256="4dbe8a2e06a816535ef43f34cec960c1e4108932438cd6dbb1d0040423f4477d"
        )
        version(
            "0.21.0", sha256="156fe5b078a7c0b2075a1f1925ec9303a608c846c93187272f52c23eea24e06d"
        )
        version(
            "0.20.0", sha256="1d2074e1458ba1e7a1d4c33341b9f09769559cd1b8c68edc32097e220c4240b8"
        )
        version(
            "0.19.0", sha256="8dffa8eaec95a81286f621639ef851c52dc4c562d365971233bbd91100c31ed2"
        )
        version(
            "0.18.0", sha256="a4d8a6444fdb7b857b26f47fdea57992b486c9522f4ff92d5a6f547d95b586ae"
        )
        version(
            "0.17.0", sha256="5acfcb757e2294a92eaa91be58ba9b42736b88b42d2937de4a78f4642b1c4933"
        )

    # Avoid the infinite symlink issue
    # This workaround is documented in PR #3543
    build_directory = "spack-build"

    variant("docs", default=False, description="Build flux-sched manpages and docs")
    variant("cuda", default=False, description="Build dependencies with support for CUDA")

    # Set default to cmake so master (and branches) use it
    build_system(
        conditional("cmake", when="@0.29.0:"),
        conditional("autotools", when="@:0.28.0"),
        default="cmake",
    )
    generator("ninja")

    conflicts("%gcc@:9.3", when="@0.34:", msg="gcc version must be 9.4 or higher")
    conflicts("%gcc@:11", when="@0.38:", msg="gcc version must be 12 or higher")
    conflicts("%clang@:14", when="@0.38:", msg="clang must be version 15 or higher")
    conflicts("flux-core@0.68:", when="@:0.38", msg="sched before 0.38 requires older core")

    depends_on("boost+system+filesystem+graph+regex@1.53,1.59:", when="@:0.28.0")
    depends_on("boost+system+filesystem+graph+regex@1.50:", when="@0.29.0:0.36.0")
    depends_on("boost+system+filesystem+graph+regex@1.66:", when="@0.37.0")
    depends_on("boost+graph@1.66:", when="@0.38.0:")
    depends_on("jansson@2.10:")
    depends_on("jansson@2.11:", when="@0.39.0:")
    depends_on("libedit")
    depends_on("libxml2@2.9.1:", when="@:0.24.0")
    depends_on("uuid")
    depends_on("yaml-cpp@0.5.1:")

    with default_args(type=("build", "link", "run")):
        depends_on("flux-core")
        depends_on("flux-core+cuda", when="+cuda")
        depends_on("flux-core@0.29.0:", when="@0.18.0")
        depends_on("flux-core@0.30.0:", when="@0.19.0")
        depends_on("flux-core@0.31.0:", when="@0.20.0")
        depends_on("flux-core@0.38.0:", when="@0.21.0:")
        depends_on("flux-core@0.78.0:", when="@0.47.0:")
        depends_on("flux-core@master", when="@master")

    with default_args(type=("build", "run")):
        depends_on("python@3.6:")
        depends_on("py-pyyaml@3.10:")
        depends_on("py-jsonschema@2.3:")

    with default_args(type=("build", "link", "test")):
        depends_on("hwloc@1.11.1:")
        depends_on("hwloc@2:", when="@0.50.0:")

    with default_args(type="build"):
        depends_on("c")
        depends_on("cxx")
        depends_on("pkgconfig")

        with when("build_system=cmake"):
            depends_on("cmake@3.18:")
            depends_on("ninja")

        # Need autotools when building from a git ref before 0.29.0
        with when("build_system=autotools"):
            depends_on("autoconf")
            depends_on("automake")
            depends_on("libtool")

        with when("+docs"):
            depends_on("doxygen", when="@0.53.0:")
            depends_on("py-breathe@4.32:", when="@0.53.0:")
            depends_on("py-docutils@0.11:", when="@0.21.0:")
            depends_on("py-sphinx@1.6.7:", when="@0.21.0:")
            depends_on("py-sphinx-rtd-theme", when="@0.21.0:")

    with default_args(type="test"):
        depends_on("jq")
        depends_on("lua")
        depends_on("valgrind")
        depends_on("which")

    # Disable t5000-valgrind.t by default due to false positives not yet
    # in the suppressions file. (This patch will be in v0.21.0)
    patch("no-valgrind.patch", when="@:0.20.0")
    patch("jobid-sign-compare-fix.patch", when="@:0.22.0")

    patch(
        "https://github.com/flux-framework/flux-sched/commit/da6156addab5ec127b36cdee03c5d1f3e458d363.patch?full_index=1",
        when="@0.42.2 %oneapi@2025:",
        sha256="b46579efa70176055f88493caa3fefbfea5a5663a33d9c561b71e83046f763c5",
    )

    def url_for_version(self, version):
        """
        Flux uses a fork of ZeroMQ's Collective Code Construction Contract
        (https://github.com/flux-framework/rfc/blob/master/spec_1.adoc).
        This model requires a repository fork for every stable release that has
        patch releases.  For example, 0.8.0 and 0.9.0 are both tags within the
        main repository, but 0.8.1 and 0.9.5 would be releases on the v0.8 and
        v0.9 forks, respectively.

        Rather than provide an explicit URL for each patch release, make Spack
        aware of this repo structure.
        """
        if version[-1] == 0:
            url = "https://github.com/flux-framework/flux-sched/releases/download/v{0}/flux-sched-{0}.tar.gz"
        else:
            url = "https://github.com/flux-framework/flux-sched-v{1}/releases/download/v{0}/flux-sched-{0}.tar.gz"
        return url.format(version.up_to(3), version.up_to(2))

    def autoreconf(self, spec, prefix):
        if os.path.exists(self.configure_abs_path):
            return
        # make sure configure doesn't get confused by the staging symlink
        with working_dir(self.configure_directory):
            # Bootstrap with autotools
            bash = which("bash", required=True)
            bash("./autogen.sh")

    @when("@:0.20")
    def patch(self):
        """Fix build with clang@13 and gcc@11"""
        filter_file("NULL", "nullptr", "resource/schema/sched_data.hpp")
        filter_file("size_t", "std::size_t", "resource/planner/planner.h")

    @property
    def lua_version(self):
        return self.spec["lua"].version.up_to(2)

    @property
    def lua_share_dir(self):
        return os.path.join("share", "lua", str(self.lua_version))

    @property
    def lua_lib_dir(self):
        return os.path.join("lib", "lua", str(self.lua_version))

    def setup_run_environment(self, env: EnvironmentModifications) -> None:
        # If this package is external, we expect the external provider to set
        # things like LUA paths. So, we early return. If the package is not
        # external, properly set these environment variables to make sure the
        # user environment is configured correctly
        if self.spec.external:
            return
        env.prepend_path(
            "LUA_PATH", os.path.join(self.spec.prefix, self.lua_share_dir, "?.lua"), separator=";"
        )
        env.prepend_path(
            "LUA_CPATH", os.path.join(self.spec.prefix, self.lua_lib_dir, "?.so"), separator=";"
        )

        env.prepend_path("FLUX_MODULE_PATH", self.prefix.lib.flux.modules)
        env.prepend_path("FLUX_MODULE_PATH", self.prefix.lib.flux.modules.sched)
        # On some systems modules are in lib64 and lib
        env.prepend_path("FLUX_MODULE_PATH", self.prefix.lib64.flux.modules)
        env.prepend_path("FLUX_MODULE_PATH", self.prefix.lib64.flux.modules.sched)
        env.prepend_path("FLUX_EXEC_PATH", self.prefix.libexec.flux.cmd)
        env.prepend_path("FLUX_RC_EXTRA", self.prefix.etc.flux)


class CMakeBuilder(CMakeBuilder):
    def cmake_args(self):
        args = []
        ver_in_src = os.path.exists(os.path.join(self.stage.source_path, "flux-sched.ver"))
        # flux-sched before v0.33 does not correctly set the version even when the file is present.
        if self.spec.satisfies("@:0.33") or not ver_in_src:
            # ref_version only exists on git versions
            try:
                ver = self.spec.version.ref_version
            except AttributeError:
                ver = self.spec.version
            args.append(self.define("FLUX_SCHED_VER", ver))
        args.append(self.define_from_variant("ENABLE_DOCS", "docs"))
        return args


class AutotoolsBuilder(AutotoolsBuilder):
    def configure_args(self):
        args = []
        if self.spec.satisfies("@0.9.0:"):
            args.append("CXXFLAGS=-Wno-uninitialized")
        if self.spec.satisfies("%clang@12:"):
            args.append("CXXFLAGS=-Wno-defaulted-function-deleted")
        if self.spec.satisfies("%oneapi"):
            args.append("CXXFLAGS=-Wno-tautological-constant-compare")
        # flux-sched's ax_boost is sometimes weird about non-system locations
        # explicitly setting the path guarantees success
        args.append("--with-boost={0}".format(self.spec["boost"].prefix))
        return args
