# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.makefile import MakefilePackage

from spack.package import *


class Skopeo(MakefilePackage):
    """skopeo is a command line utility that performs various operations on
    container images and image repositories."""

    homepage = "https://github.com/containers/skopeo"
    url = "https://github.com/containers/skopeo/archive/v0.1.39.tar.gz"

    maintainers("robertexternbrink")

    license("Apache-2.0")

    version("1.25.2", sha256="d2ebe154195934908e2dd8d992bfda5dc554e1f5d8586c49b6a931fd69563d24")
    version("0.1.40", sha256="ee1e33245938fcb622f5864fac860e2d8bfa2fa907af4b5ffc3704ed0db46bbf")
    version("0.1.39", sha256="e9d70f7f7b891675a816f06a22df0490285ad20eefbd91f5da69ca12f56c29f2")
    version("0.1.38", sha256="104ceb9c582dc5c3a49dd1752c4c326bba03f2f801596f089372e831f48ed705")
    version("0.1.37", sha256="49c0c1b2c2f32422d3230f827ae405fc554fb34af41a54e59b2121ac1500505d")
    version("0.1.36", sha256="42f9b0bf53ae44bc294be400e2c5259f977ffa4d5dbac3576b0b5e23d59791fd")

    depends_on("c", type="build")  # generated

    depends_on("go")
    depends_on("go@1.26:", type="build", when="@1.25:")
    depends_on("go-md2man", type="build")
    depends_on("pkgconfig", type="build", when="@1.25:")
    depends_on("gpgme")
    depends_on("libassuan")
    depends_on("libgpg-error")
    depends_on("lvm2")
    depends_on("sqlite", when="@1.25:")

    def setup_build_environment(self, env):
        if self.spec.satisfies("@1.25:"):
            env.set("CGO_ENABLED", "1")
            env.set("GOTOOLCHAIN", "local")
            env.set("GOFLAGS", "-mod=vendor")

    def edit(self, spec, prefix):
        if spec.satisfies("@1.25:"):
            filter_file(
                '"/etc/containers"',
                f'"{prefix.etc.containers}"',
                "vendor/go.podman.io/storage/pkg/configfile/path.go",
                string=True,
            )
            filter_file(
                '"/var/lib/containers/sigstore"',
                f'"{prefix.var.lib.containers.sigstore}"',
                "vendor/go.podman.io/image/v5/docker/registries_d.go",
                string=True,
            )
            return

        grep = which("grep", required=True)
        files = grep(
            "-lR",
            "/etc/containers/",
            "vendor",
            output=str,
            env={"PATH": "/usr/bin:/bin:/usr/sbin:/sbin"},
        )

        for f in files.splitlines():
            edit = FileFilter(f)
            edit.filter("/etc/containers/", "{0}/etc/containers/".format(prefix))

    def build(self, spec, prefix):
        if spec.satisfies("@1.25:"):
            make("bin/skopeo", "GOPROXY=off")
        else:
            make("binary-local")

    def install(self, spec, prefix):
        if spec.satisfies("@1.25:"):
            make(
                "install",
                "GOPROXY=off",
                "DESTDIR=",
                f"PREFIX={prefix}",
                f"CONTAINERSCONFDIR={prefix.etc.containers}",
                f"LOOKASIDEDIR={prefix.var.lib.containers.sigstore}",
            )
        else:
            make(
                "binary-local",
                "install",
                "DESTDIR={0}".format(prefix),
                "PREFIX={0}".format(prefix),
            )
