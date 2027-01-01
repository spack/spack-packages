# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)
from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyMariadb(PythonPackage):
    """A module for connecting to mariaDB databases"""

    homepage = "https://github.com/mariadb-corporation/mariadb-connector-python"
    pypi = "mariadb/mariadb-1.1.5.post3.tar.gz"

    license("LGPL-2.1")

    version("1.1.15", sha256="91753a40e1614357b8118beed30b818e7d10c3078a2f47d5a77d80e40f4342d0")
    version(
        "1.1.5.post3", sha256="f9336dd4cb3207e621933bb5221f33fac0d7184db64dc44c70531430f4ecdcee"
    )
    version(
        "1.0.10",
        sha256="79028ba6051173dad1ad0be7518389cab70239f92b4ff8b8813dae55c3f2c53d",
        url="https://www.pypi.org/packages/source/m/mariadb/mariadb-1.0.10.zip",
    )

    depends_on("c", type="build")  # generated

    depends_on("python@3.11:", type=("build", "run"), when="@1.1.15:")
    depends_on("py-setuptools", type="build")
    depends_on("py-packaging", type=("build", "run"))
    depends_on("mariadb-c-client", type=("build", "link", "run"))
    depends_on("mariadb-c-client@3.3.1:", type=("build", "link", "run"), when="@1.1.6:")
