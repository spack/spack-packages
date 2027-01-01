# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

import os

from spack_repo.builtin.build_systems import cargo
from spack_repo.builtin.build_systems.cargo import CargoPackage
from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyTy(PythonPackage, CargoPackage):
    """An extremely fast Python type checker, written in Rust."""

    homepage = "https://github.com/astral-sh/ty/"
    pypi = "ty/ty-0.0.1a29.tar.gz"
    supplier = "Organization: Astral"

    license("MIT")
    maintainers("adamjstewart")

    version("1.3.0", sha256="3d623e17951f882b279317e4b55b81b04f30b1e0a291edb1f253273e694c2179")
    version("1.0.0", sha256="f44c2c8febc10a3ef0a6afddf694ded0d7a6ce07f5a8f586ba6989cfba9cfc40")
    version("0.0.98", sha256="91778c8201da22ba553fb51c5b01c346b7ab37bbf0267536c86e5be4f09467ad")
    version("0.0.85", sha256="ef442cbc2fd6dad02eb00dee4213c1e0f18e09bcbeec2cdce6aa802603c5c6bb")
    version("0.0.72", sha256="ec2b8066b618df18cab4cb8e992f8da45d360332acb23fa34df7fa29cd1b9d3a")
    version("0.0.30", sha256="c982207640e7d75331b81031ebfb884ab858ed26ab16d7c086ac4942e2771846")
    version("0.0.29", sha256="e7936cca2f691eeda631876c92809688dbbab68687c3473f526cd83b6a9228d8")
    version("0.0.28", sha256="1fbde7bc5d154d6f047b570d95665954fa83b75a0dce50d88cf081b40a27ea32")
    version("0.0.21", sha256="a4c2ba5d67d64df8fcdefd8b280ac1149d24a73dbda82fa953a0dff9d21400ed")
    version("0.0.20", sha256="ebba6be7974c14efbb2a9adda6ac59848f880d7259f089dfa72a093039f1dcc6")
    version("0.0.17", sha256="847ed6c120913e280bf9b54d8eaa7a1049708acb8824ad234e71498e8ad09f97")
    version("0.0.16", sha256="a999b0db6aed7d6294d036ebe43301105681e0c821a19989be7c145805d7351c")
    version("0.0.15", sha256="4f9a5b8df208c62dba56e91b93bed8b5bb714839691b8cff16d12c983bfa1174")
    version("0.0.14", sha256="a691010565f59dd7f15cf324cdcd1d9065e010c77a04f887e1ea070ba34a7de2")
    version("0.0.13", sha256="7a1d135a400ca076407ea30012d1f75419634160ed3b9cad96607bf2956b23b3")
    version("0.0.12", sha256="cd01810e106c3b652a01b8f784dd21741de9fdc47bd595d02c122a7d5cefeee7")
    version("0.0.11", sha256="ebcbc7d646847cb6610de1da4ffc849d8b800e29fd1e9ebb81ba8f3fbac88c25")
    version("0.0.10", sha256="0a1f9f7577e56cd508a8f93d0be2a502fdf33de6a7d65a328a4c80b784f4ac5f")
    version("0.0.2", sha256="e02dc50b65dc58d6cb8e8b0d563833f81bf03ed8a7d0b15c6396d486489a7e1d")
    version(
        "0.0.1a29",
        sha256="43bb55fd467a057880d62ad4bbb048223fd4fba7d8e4d7d5372a0f4881da83fe",
        deprecated=True,
    )

    # PythonPackage builds via maturin and preserves the `python -m ty` entry
    # point; CargoPackage builds the bare Rust binary as an alternative.
    build_system("python_pip", "cargo", default="python_pip")

    with default_args(type="build"):
        depends_on("c")
        depends_on("gmake")
        # ruff/Cargo.toml
        depends_on("rust@1.98:", when="@0.0.105:")
        depends_on("rust@1.97:", when="@0.0.85:")
        depends_on("rust@1.95:", when="@0.0.60:")
        depends_on("rust@1.92:", when="@0.0.25:")
        depends_on("rust@1.91:", when="@0.0.15:")
        depends_on("rust@1.90:", when="@0.0.2:")
        depends_on("rust@1.89:")

    with when("build_system=python_pip"):
        with default_args(type="build"):
            depends_on("py-maturin@1")

    def test_imports(self):
        """import the ty module"""
        if self.spec.satisfies("build_system=python_pip"):
            super().test_imports()


class CargoBuilder(cargo.CargoBuilder):
    @property
    def build_directory(self):
        # ty is built as a crate of the ruff workspace (ruff/crates/ty)
        return os.path.join(self.pkg.stage.source_path, "ruff", "crates", "ty")

    @property
    def build_args(self):
        return ["--locked", "--bin", "ty"]
