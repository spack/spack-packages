# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

import os

from spack_repo.builtin.build_systems import cargo
from spack_repo.builtin.build_systems.cargo import CargoPackage
from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyRuff(PythonPackage, CargoPackage):
    """An extremely fast Python linter and code formatter, written in Rust."""

    homepage = "https://docs.astral.sh/ruff"
    pypi = "ruff/ruff-0.0.276.tar.gz"
    git = "https://github.com/astral-sh/ruff.git"
    supplier = "Organization: Astral"

    license("MIT")
    maintainers("adamjstewart")

    version("0.17.6", sha256="2b04276561331300325040bdca21460770029ec574d4c479099e39e8ad1ed43c")
    version("0.17.4", sha256="f32d178b50e826e00f6c6c1be3f56333068acb9b67fe167143527fa9b81e890d")
    version("0.16.10", sha256="eff4728c4eaae93f0955cd264d24b2ab348e74bf59986ccf282ba6dc16b3b017")
    version("0.16.0", sha256="e460aafd5495ec89efaa6ced2e4a9a581116451e1c88b9d37ef497e0f8e93982")
    version("0.15.10", sha256="d1f86e67ebfdef88e00faefa1552b5e510e1d35f3be7d423dc7e84e63788c94e")
    version("0.15.0", sha256="6bdea47cdbea30d40f8f8d7d69c0854ba7c15420ec75a26f463290949d7f7e9a")
    version("0.13.0", sha256="5b4b1ee7eb35afae128ab94459b13b2baaed282b1fb0f472a73c82c996c8ae60")
    version("0.12.4", sha256="13efa16df6c6eeb7d0f091abae50f58e9522f3843edb40d56ad52a5a4a4b6873")
    version("0.12.0", sha256="4d047db3662418d4a848a3fdbfaf17488b34b62f527ed6f10cb8afd78135bc5c")
    version("0.11.1", sha256="f2e209a283c9fa423e268cad015ec4fb249178608f755fb67491ff175ecbffbf")
    version("0.9.1", sha256="fd2b25ecaf907d6458fa842675382c8597b3c746a2dde6717fe3415425df0c17")
    version("0.8.1", sha256="3583db9a6450364ed5ca3f3b4225958b24f78178908d5c4bc0f46251ccca898f")
    version("0.8.0", sha256="a7ccfe6331bf8c8dad715753e157457faf7351c2b69f62f32c165c2dbcbacd44")
    version("0.6.5", sha256="4d32d87fab433c0cf285c3683dd4dae63be05fd7a1d65b3f5bf7cdd05a6b96fb")
    version("0.5.7", sha256="8dfc0a458797f5d9fb622dd0efc52d796f23f0a1493a9527f4e49a550ae9a7e5")
    version("0.4.5", sha256="286eabd47e7d4d521d199cab84deca135557e6d1e0f0d01c29e757c3cb151b54")
    version("0.4.0", sha256="7457308d9ebf00d6a1c9a26aa755e477787a636c90b823f91cd7d4bea9e89260")
    version("0.3.7", sha256="d5c1aebee5162c2226784800ae031f660c350e7a3402c4d1f8ea4e97e232e3ba")
    version("0.3.0", sha256="0886184ba2618d815067cf43e005388967b67ab9c80df52b32ec1152ab49f53a")
    version("0.1.6", sha256="1b09f29b16c6ead5ea6b097ef2764b42372aebe363722f1605ecbcd2b9207184")

    # PythonPackage builds via maturin and preserves the `python -m ruff` entry
    # point; CargoPackage builds the bare Rust binary as an alternative.
    build_system("python_pip", "cargo", default="python_pip")

    with default_args(type="build"):
        depends_on("c")
        depends_on("gmake")

        # Found in Cargo.toml
        depends_on("rust@1.98:", when="@0.17.6:")
        depends_on("rust@1.97:", when="@0.16.10:")
        depends_on("rust@1.95:", when="@0.15.22:")
        depends_on("rust@1.94:", when="@0.15.16:")
        depends_on("rust@1.93:", when="@0.15.12:")
        depends_on("rust@1.92:", when="@0.15.8:")
        depends_on("rust@1.91:", when="@0.15.0:")
        depends_on("rust@1.90:", when="@0.14.10:")
        depends_on("rust@1.89:", when="@0.14.4:")
        depends_on("rust@1.88:", when="@0.13.1:")
        depends_on("rust@1.87:", when="@0.12.10:")
        depends_on("rust@1.86:", when="@0.12.2:")
        depends_on("rust@1.85:", when="@0.11.11:")
        depends_on("rust@1.84:", when="@0.11.4:")
        depends_on("rust@1.83:", when="@0.9.8:")
        depends_on("rust@1.80:", when="@0.7.1:")
        depends_on("rust@1.76:", when="@0.5.6:")
        depends_on("rust@1.71:")

    with when("build_system=python_pip"):
        with default_args(type="build"):
            depends_on("py-maturin@1.9.3:1", when="@0.15.7:")
            depends_on("py-maturin@1.9:1", when="@0.12.7:")
            depends_on("py-maturin@1")

    def test_imports(self):
        """import the ruff module"""
        if self.spec.satisfies("build_system=python_pip"):
            super().test_imports()


class CargoBuilder(cargo.CargoBuilder):
    @property
    def build_directory(self):
        # the binary crate was named ruff_cli before 0.2.0
        crate = "ruff_cli" if self.spec.satisfies("@:0.1") else "ruff"
        return os.path.join(self.pkg.stage.source_path, "crates", crate)

    @property
    def build_args(self):
        return ["--locked"]
