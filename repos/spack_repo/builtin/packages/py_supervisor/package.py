# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PySupervisor(PythonPackage):
    """A system for controlling process state under UNIX"""

    homepage = "https://supervisord.org"
    pypi = "supervisor/supervisor-4.2.4.tar.gz"

    maintainers("robertexternbrink")

    version("4.3.0", sha256="4a2bf149adf42997e1bb44b70c43b613275ec9852c3edacca86a9166b27e945e")
    version("4.2.4", sha256="40dc582ce1eec631c3df79420b187a6da276bbd68a4ec0a8f1f123ea616b97a2")

    depends_on("python@3.4:", type=("build", "run"))
    depends_on("py-setuptools", type="build")
    depends_on("py-setuptools", type="run", when="@:4.2")
    depends_on("py-setuptools", type="run", when="@4.3: ^python@:3.7")
