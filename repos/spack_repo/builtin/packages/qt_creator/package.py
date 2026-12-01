# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

import json
from pathlib import Path
from zipfile import ZipFile

from spack_repo.builtin.build_systems.cmake import CMakePackage, generator
from spack_repo.builtin.build_systems.qmake import QMakePackage

from spack.package import *


class QtCreator(CMakePackage, QMakePackage):
    """The Qt Creator IDE."""

    homepage = "https://www.qt.io/ide/"
    url = "https://download.qt.io/official_releases/qtcreator/4.8/4.8.0/qt-creator-opensource-src-4.8.0.tar.gz"

    list_url = "https://download.qt.io/official_releases/qtcreator/"
    list_depth = 2

    maintainers("robertexternbrink")

    version("21.0.0", sha256="04972d11e8816bb0e68c2b3ec8add85e9fc012a0fcc51079d7491c03b216d3c9")
    version("5.0.3", sha256="797fe2518b0b9d187b34215a7d08d2911bb0a2fb07b556c6e3762b334d107cc0")
    version("4.8.0", sha256="4c4813454637141a45aa8f18be5733e4ba993335d95940aadf12fda66cf6f849")

    default_buildsystem = "qmake"
    build_system(
        conditional("cmake", when="@21:"), conditional("qmake", when="@:5"), default="cmake"
    )
    generator("ninja", "make")

    depends_on("qt@5.6.0:+opengl", when="build_system=qmake")
    # Qt Creator comes bundled with its own copy of sqlite. Qt has a build
    # dependency on Python, which has a dependency on sqlite. If Python is
    # built with a different version of sqlite than the bundled copy, it will
    # cause symbol conflict. Force Spack to build with the same version of
    # sqlite as the bundled copy.
    # depends_on('sqlite@3.8.10.2', when='@:4.4.0')
    depends_on("sqlite@3.8.10.3:", when="@4.8.0: build_system=qmake")

    # Qt Creator 4.3.0+ requires a C++14 compiler
    conflicts("%gcc@:4.8", when="@4.3.0: build_system=qmake")

    with when("build_system=cmake"):
        depends_on("c", type="build")
        depends_on("cxx", type="build")
        depends_on("cmake@3.20:", type="build")
        depends_on("go@1.21.7:", type="build")
        depends_on("libarchive libs=shared")
        depends_on("llvm@14:+clang")
        depends_on("qt-base@6.8.3:+gui+network+opengl+sql+sqlite+widgets")
        depends_on("qt-declarative@6.8.3:")
        depends_on("qt-quick3d@6.8.3:")
        depends_on("qt-quicktimeline@6.8.3:")
        depends_on("qt-svg@6.8.3:+widgets")
        depends_on("qt-tools@6.8.3:+assistant+designer+linguist")

        with when("platform=linux"):
            depends_on("qt-base+dbus")
            depends_on("libsecret")
            depends_on("pkgconfig", type="build")

        conflicts("%gcc@:10", when="platform=linux")

    # Keep the CmdBridge module inputs in sync with the upstream go.mod and go.sum.
    cmdbridge_modules = (
        (
            "github.com/fsnotify/fsnotify",
            "v1.7.0",
            "f98f08a95224f2c7a77b62aa4840cefe4970f0ff00e0a027d7e457c3df752bb2",
        ),
        (
            "github.com/fxamacker/cbor/v2",
            "v2.5.0",
            "9ae102297c495ce7174dbdeedacb34e4b3c5d773dd8171684b655c28ce652863",
        ),
        (
            "github.com/x448/float16",
            "v0.8.4",
            "73b24a41037ea999ab66851e3798a0973dbb1f214925915b01f0820f7b2f1500",
        ),
        (
            "golang.org/x/sys",
            "v0.17.0",
            "b49fb9baa2cd133596927ef070ce74bf38223d97e7c81ef73fe1e8b2ab3639cd",
        ),
    )
    for go_module, version_name, checksum in cmdbridge_modules:
        archive = f"{version_name}.zip"
        resource(
            name=go_module.replace("/", "-"),
            url=f"https://proxy.golang.org/{go_module}/@v/{archive}",
            sha256=checksum,
            expand=False,
            destination=f"spack-go-proxy/{go_module}/@v",
            placement={archive: archive},
            when="@=21.0.0",
        )

    def url_for_version(self, version):
        releases = "https://download.qt.io/official_releases/qtcreator"
        extension = "tar.xz" if version >= Version("21") else "tar.gz"
        archive = f"qt-creator-opensource-src-{version}.{extension}"
        return f"{releases}/{version.up_to(2)}/{version}/{archive}"

    def setup_build_environment(self, env: EnvironmentModifications) -> None:
        if self.spec.satisfies("build_system=qmake"):
            env.set("INSTALL_ROOT", self.prefix)
        else:
            env.set("GOCACHE", join_path(self.stage.path, "go-build"))
            env.set("GOMODCACHE", join_path(self.stage.path, "go-mod"))
            env.set("GOENV", "off")
            env.set("GOPROXY", "off")
            env.set("GOSUMDB", "off")
            env.set("GOTOOLCHAIN", "local")

    def qmake_args(self):
        return ["-r"]

    @run_before("cmake")
    def vendor_cmdbridge_modules(self):
        source = Path(self.stage.source_path)
        proxy = source / "spack-go-proxy"
        # Reconstruct the local Go proxy from the four checksum-verified archives.
        for module, version_name, _ in self.cmdbridge_modules:
            module_dir = proxy / module / "@v"
            with ZipFile(module_dir / f"{version_name}.zip") as archive:
                go_mod = archive.read(f"{module}@{version_name}/go.mod")
            (module_dir / f"{version_name}.mod").write_bytes(go_mod)
            (module_dir / f"{version_name}.info").write_text(
                json.dumps({"Version": version_name}) + "\n", encoding="utf-8"
            )

        go = Executable(self.spec["go"].prefix.bin.go)
        go.add_default_env("GOPROXY", proxy.as_uri())
        with working_dir(source / "src/libs/gocmdbridge/server/go"):
            go("mod", "vendor")

    def cmake_args(self):
        return [
            self.define("GO_BIN", self.spec["go"].prefix.bin.go),
            self.define("CMDBRIDGE_BUILD_VENDOR_MODE", True),
            self.define("QTC_USE_SYSTEM_LIBARCHIVE", True),
        ]
