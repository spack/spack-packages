# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.makefile import MakefilePackage

from spack.package import *


class Prometheus(MakefilePackage):
    """Prometheus, a Cloud Native Computing Foundation project, is a
    systems and service monitoring system."""

    homepage = "https://prometheus.io/"
    url = "https://github.com/prometheus/prometheus/archive/refs/tags/v2.55.1.tar.gz"

    maintainers("robertexternbrink")

    license("Apache-2.0")

    version("3.16.0", sha256="2709a3bd43f9d15e0cecfc33ab473d011e2a69ab29265b91398cc1b8561403c0")
    version("2.55.1", sha256="f48251f5c89eea6d3b43814499d558bacc4829265419ee69be49c5af98f79573")
    version("2.19.2", sha256="f77017846259d01f281ded0d70af834e06ee489d325c9c84de0e68c7d505b42b")
    version("2.19.1", sha256="c5bdfb3653b82c1d26e5e14feadf644692289fae42a48e2567629aa2c4a02fc4")
    version("2.18.2", sha256="01b4d55aae0a43c9eecb5a660648e45e74ea20f9d4558ff6533058f2050aabd1")
    version("2.17.1", sha256="443590c1896cf5096b75d4a30e45381c84a5d17712dc714109ea8cf418b275ac")
    version("2.17.0", sha256="c94b13677003838d795c082b95878903d43cd21ab148996d39f1900f00370c97")

    resource(
        name="prebuilt-web-ui",
        url="https://github.com/prometheus/prometheus/releases/download/v3.16.0/"
        "prometheus-web-ui-3.16.0.tar.gz",
        sha256="000a45231f6dd22a5703218aad3ee11da125c8a44d1824a27670416c07531001",
        destination=".prebuilt-ui",
        placement="static",
        when="@3.16.0",
    )
    resource(
        name="promu-source",
        url="https://github.com/prometheus/promu/archive/refs/tags/v0.20.0.tar.gz",
        sha256="2d2cfa1dbd56234580883c6bfc38b512a8795d67d3c5f2a15bf55c459dd9f21e",
        placement="promu-source",
        when="@3.16.0",
    )

    depends_on("c", type="build")  # generated

    depends_on("go@1.26.7:", type="build", when="@3.16:")
    depends_on("go@1.17:", type="build", when="@2.37.0:")
    depends_on("go@1.16:", type="build", when="@2.33.0:")
    depends_on("go@1.14:", type="build", when="@2.23.0:")
    depends_on("go@1.13:", type="build", when="@2.17.0:")

    depends_on("node-js@16:", type="build", when="@2.31.0:2")
    depends_on("node-js@11.10.1:", type="build", when="@:2")

    depends_on("npm@7:", type="build", when="@2.31.0:2")
    depends_on("npm", type="build", when="@2.30.0:2")
    depends_on("yarn@1", type="build", when="@:2.29.2")

    def setup_build_environment(self, env):
        if self.spec.satisfies("@3.16:"):
            env.set("GOWORK", join_path(self.stage.source_path, "go.work"))

    def build(self, spec, prefix):
        args = []
        if spec.satisfies("@3.16:"):
            source = self.stage.source_path
            promu = join_path(source, "promu-bin")
            go = which("go", required=True)
            with working_dir("promu-source"):
                go(
                    "build",
                    "-mod=readonly",
                    "-o",
                    promu,
                    ".",
                    extra_env={"GOWORK": "off", "CGO_ENABLED": "0"},
                )
            args.append(f"PROMU={promu}")
            assets = join_path(source, ".prebuilt-ui", "static")
            args.append(f"PREBUILT_ASSETS_STATIC_DIR={assets}")
        make("build", *args, parallel=False)

    def install(self, spec, prefix):
        mkdirp(prefix.bin)
        install("prometheus", prefix.bin)
        install("promtool", prefix.bin)
        if spec.satisfies("@:2.19.2"):
            install("tsdb/tsdb", prefix.bin)
        install_tree("documentation", prefix.documentation)
