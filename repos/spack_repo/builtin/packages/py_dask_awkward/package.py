# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyDaskAwkward(PythonPackage):
    """Connecting awkward-array and Dask."""

    homepage = "https://github.com/dask-contrib/dask-awkward"
    pypi = "dask_awkward/dask_awkward-2025.5.0.tar.gz"

    maintainers("wdconinc")

    license("BSD-3-Clause", checked_by="wdconinc")

    version("2026.12.0", sha256="07a280ab31f062a3081496fd9a9d48db7da39d45d227d49dbeb013ec3c5b93b8")
    version("2025.9.0", sha256="46712213abc0546bfd1941c4137ded185ade669a96ec6d0b6a2061219e802269")
    version("2025.5.0", sha256="2e6e71562055b9b7eadaab5e66b23a78d23274487ebf38669bfd82e7346f3659")
    version("2024.12.2", sha256="13c5ef32c5489e9e32e9f9163eb13e045f722ed6ed0f17ce1e07f892fc77a547")

    variant("io", default=False, description="Add support for IO")

    depends_on("python@3.8:", type=("build", "run"))
    depends_on("python@3.9:", type=("build", "run"), when="@2025.3.0:")
    depends_on("python@3.10:", type=("build", "run"), when="@2026.2.1:")
    depends_on("python@3.11:", type=("build", "run"), when="@2026.12.0:")

    depends_on("py-hatchling@1.8.0:", type="build")
    depends_on("py-hatch-vcs", type="build")

    depends_on("py-awkward@2.5.1:", type=("build", "run"))
    depends_on("py-awkward@2.8.12:", type=("build", "run"), when="@2026.2.0:")
    depends_on("py-dask@2023.04:2025.3", type=("build", "run"))
    depends_on("py-cachetools", type=("build", "run"))
    depends_on("py-typing-extensions@4.8.0:", type=("build", "run"))

    depends_on("py-pyarrow", type=("build", "run"), when="+io")
