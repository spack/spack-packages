# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPynvim(PythonPackage):
    """Neovim python client"""

    homepage = "https://pynvim.readthedocs.io/en/latest/"
    pypi = "pynvim/pynvim-0.4.3.tar.gz"

    maintainers("trws")

    license("Apache-2.0")

    version("0.6.0", sha256="0ffcb879322d08f9e9061e1123dd58ba3a5ccfbd4999bb1157bac525822aa590")
    version("0.4.3", sha256="3a795378bde5e8092fbeb3a1a99be9c613d2685542f1db0e5c6fd467eed56dff")

    depends_on("py-setuptools", type="build")
    depends_on("py-greenlet", type=("build", "run"))

    depends_on("py-msgpack@0.5:", type=("build", "run"))
    depends_on("python@3.7:", when="@0.5:", type=("build", "run"))
    depends_on("py-greenlet@3:", when="@0.5:", type=("build", "run"))
    depends_on("py-typing-extensions@4.5:", when="@0.5.2: %python@:3.11", type=("build", "run"))
    depends_on("py-msgpack@1:", when="@0.6:", type=("build", "run"))
