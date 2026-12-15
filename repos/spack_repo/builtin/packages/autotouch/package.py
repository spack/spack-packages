# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.go import GoPackage

from spack.package import *


class Autotouch(GoPackage):
    """Official Go CLI and SDK for the Autotouch AI REST API."""

    homepage = "https://www.autotouch.ai"
    url = "https://github.com/Autotouch-AI/autotouch-go/archive/refs/tags/v0.2.0.tar.gz"
    git = "https://github.com/Autotouch-AI/autotouch-go.git"

    maintainers("nicolonic")

    license("MIT", checked_by="nicolonic")

    version("0.2.0", sha256="d718227d956c933a1a849d53585a96aaa8231030b8a0eb158f8f97acfd2dd876")

    depends_on("go@1.21:", type="build")

    build_directory = "cmd/autotouch"

    @property
    def ldflags(self):
        return [f"-X main.version={self.spec.version}"]
