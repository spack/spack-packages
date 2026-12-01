# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

import glob

from spack_repo.builtin.build_systems.python import PythonPackage, PythonPipBuilder

from spack.package import *


class PyTensorboardDataServer(PythonPackage):
    """Fast data loading for TensorBoard"""

    homepage = "https://github.com/tensorflow/tensorboard/tree/master/tensorboard/data/server"
    git = "https://github.com/tensorflow/tensorboard"

    maintainers("robertexternbrink")

    license("Apache-2.0")

    version(
        "0.7.2",
        sha256="02a510803df83cc66564964a0087adc6e2aabcb0b7617b7258b80e3115624bdd",
        url="https://github.com/tensorflow/tensorboard/archive/refs/tags/data-server-v0.7.2.tar.gz",
    )
    version("0.7.0", commit="f1cb31c86d871e0258250248ab9488575410e784")
    version("0.6.1", commit="6acf0be88b5727e546dd64a8b9b12d790601d561")

    depends_on("c", type="build")
    depends_on("py-setuptools", type="build")
    depends_on("py-wheel", type="build", when="@0.7.2:")
    depends_on("protobuf", type="build", when="@0.7.2:")
    depends_on("python@3.7:", type=("build", "run"), when="@0.7.2:")
    depends_on("rust@1.78:", type="build", when="@0.7.2:")
    depends_on("rust+dev", type="build", when="@:0.7.1")
    depends_on("rust@:1.89+dev", type="build", when="@:0.6")

    # https://github.com/tensorflow/tensorboard/issues/5713
    patch(
        "https://github.com/tensorflow/tensorboard/commit/b085eab93a689230f24d3bba6a8caf75b387f1b9.patch?full_index=1",
        sha256="ce5d221a3302cba1ee7948d6c9e7d4ce053c392b3849a1290a5210905d8e8cbd",
        when="@0.6.1",
    )
    patch(
        "https://github.com/tensorflow/tensorboard/commit/1675de9a2c905ef6cc8ecaa59394cb2fb52489db.patch?full_index=1",
        sha256="8cbd5feb7235d3944fd05ba1f3e16ed3fa0e2212680d6e060c19489be372d6c5",
        when="@0.6.1",
    )
    patch("time-rust-compatibility.patch", when="@=0.7.2")

    def install(self, spec, prefix):
        with working_dir(join_path("tensorboard", "data", "server")):
            cargo = which("cargo", required=True)
            cargo_args = ["build", "--release"]
            if spec.satisfies("@0.7.2:"):
                cargo.add_default_env("PROTOC", spec["protobuf"].prefix.bin.protoc)
                cargo.add_default_env("PROTOC_INCLUDE", spec["protobuf"].prefix.include)
                cargo_args.append("--locked")
            cargo(*cargo_args)

        with working_dir(join_path("tensorboard", "data", "server", "pip_package")):
            build_wheel_args = [
                "build.py",
                "--out-dir={0}".format(self.stage.source_path),
                "--server-binary={0}".format(
                    join_path(
                        self.stage.source_path,
                        "tensorboard",
                        "data",
                        "server",
                        "target",
                        "release",
                        "rustboard",
                    )
                ),
            ]
            if spec.satisfies("@0.7.2: platform=linux"):
                # Tag the wheel for the Linux host that built the server.
                build_wheel_args.append("--platform=linux")
            python(*build_wheel_args)

        wheel = glob.glob("*.whl")[0]
        pip(*PythonPipBuilder.std_args(), f"--prefix={prefix}", wheel)
