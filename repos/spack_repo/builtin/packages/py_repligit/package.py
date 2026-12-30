# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyRepligit(PythonPackage):
    """A Git client for mirroring multiple remotes without storing state."""

    homepage = "https://github.com/LLNL/repligit"
    pypi = "repligit/repligit-0.1.0.tar.gz"
    git = "https://github.com/LLNL/repligit.git"

    maintainers("alecbcs", "cmelone")

    license("Apache-2.0 WITH LLVM-exception")

    version("main", branch="main")
    version("0.5.0", sha256="c24fa450ba3a796cd832a7447b75df41fddaca52029271d6dcec535675260f29")
    version("0.3.0", sha256="745110770ab715b255bfa156e614e2a1e4050c162d8522d1ce3be84e1e99655d")
    version("0.2.0", sha256="d0d479e56e8396a6eaebea1e65a7cd3346d9c543a7a380dd9be589ed4ad69bb2")
    version("0.1.1", sha256="e1fec2b080dd657502b967148fbb7dd5d33eb02fc47a2e91ed7bbfebf082410e")
    version("0.1.0", sha256="9beac1a14542704f2e5af6a2f3d391d8adf2112ae3c70e98339db251a9e1079e")

    variant("aiohttp", default="False", description="Enable aiohttp support")

    conflicts("python@:3.12", when="@0.1.0")

    depends_on("python@3.10:", type=("build", "run"))
    depends_on("py-hatchling", type="build")
    depends_on("py-hatch-vcs", when="@0.4:", type="build")

    depends_on("py-aiohttp", type=("build", "run"), when="+aiohttp")
