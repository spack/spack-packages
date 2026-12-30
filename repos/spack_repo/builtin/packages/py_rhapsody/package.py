# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyRhapsody(PythonPackage):
    """Runtime system for executing heterogeneous HPC-AI workflows with dynamic
    task graphs on high-performance computing infrastructures."""

    homepage = "https://radical-cybertools.github.io/rhapsody/"
    git = "https://github.com/radical-cybertools/rhapsody.git"
    url = "https://pypi.io/packages/source/r/rhapsody-py/rhapsody_py-0.8.0.tar.gz"

    maintainers("andre-merzky", "AymenFJA")

    license("MIT")

    version("main", branch="main")
    version("0.8.0", sha256="dc9a2d07abed1665f6b009cac37a08e2722ba6d03d41d3b12088b66611f9c19f")

    variant("dask", default=False, description="Enable the Dask execution backend")
    variant("telemetry", default=False, description="Enable OpenTelemetry metrics and tracing")

    with default_args(type="build"):
        depends_on("py-setuptools@61:")

    with default_args(type=("build", "run")):
        depends_on("python@3.11:")
        depends_on("py-pydantic@2:")
        depends_on("py-typeguard@4:")
        depends_on("py-requests@2.25:")
        # Required by ConcurrentExecutionBackend(ProcessPoolExecutor()),
        # omitted from [project].dependencies (transitive when +dask):
        #   depends_on("py-cloudpickle")

        with when("+dask"):
            depends_on("py-dask@2023:+distributed")

        with when("+telemetry"):
            depends_on("py-opentelemetry-sdk@1.30:")
            depends_on("py-nvidia-ml-py")
            depends_on("py-psutil@5.9:")

    # Upstream extras "dragon", "ai", and "orbit" require py-dragonhpc or
    # py-radical-orbit, which are not packaged in Spack builtin yet.
