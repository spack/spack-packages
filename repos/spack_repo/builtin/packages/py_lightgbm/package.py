# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyLightgbm(PythonPackage):
    """LightGBM is a gradient boosting framework that uses tree
    based learning algorithms."""

    homepage = "https://github.com/microsoft/LightGBM"
    pypi = "lightgbm/lightgbm-3.1.1.tar.gz"

    license("MIT")

    version("4.7.0", sha256="f8e20f682c9aabd000bcf4a7ed8aa6f473c1adfecccae34ec24e823d156f4af0")
    # CVE-2024-43598
    version(
        "3.1.1",
        sha256="babece2e3613e97748a67ed45387bb0e984bdb1f4126e39f010fbfe7503c7b20",
        deprecated=True,
    )

    variant("mpi", default=False, description="Build with mpi support")

    depends_on("c", type="build")
    depends_on("cxx", type="build")  # generated

    depends_on("python@3.10:", type=("build", "run"), when="@4.7:")
    depends_on("py-scikit-build-core@0.11.0:", type="build", when="@4.7:")
    depends_on("py-scikit-build-core@0.4.4:", type="build", when="@4:")
    depends_on("py-setuptools", type="build", when="@:3")
    # in newer pip versions --install-option does not exist
    depends_on("py-pip@:23.0", when="@:3 +mpi", type="build")
    depends_on("py-wheel", type=("build", "run"), when="@:3")
    depends_on("py-narwhals@1.15:", type=("build", "run"), when="@4.7:")
    depends_on("py-numpy", type=("build", "run"))
    depends_on("py-numpy@1.21.3:", type=("build", "run"), when="@4.7:")
    # https://github.com/microsoft/LightGBM/issues/6454
    # https://github.com/microsoft/LightGBM/pull/6439
    depends_on("py-numpy@:1", when="@:4.3", type=("build", "run"))
    depends_on("py-scipy", type=("build", "run"))
    depends_on("py-scikit-learn@:0.21,0.22.1:", type=("build", "run"), when="@:3")

    depends_on("cmake@3.8:", type="build")
    depends_on("cmake@3.28:", type="build", when="@4.6:")
    depends_on("ninja@1.11:", type="build", when="@4:")

    depends_on("mpi", when="+mpi")

    def install_options(self, spec, prefix):
        args = []

        if spec.satisfies("@:3 +mpi"):
            args.append("--mpi")

        return args

    def config_settings(self, spec, prefix):
        if spec.satisfies("@4: +mpi"):
            return {"cmake.define.USE_MPI": "ON"}
        return {}
