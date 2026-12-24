# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyMoocore(PythonPackage):
    """Core algorithms for multi-objective optimization."""

    homepage = "https://multi-objective.github.io/moocore/python/"
    pypi = "moocore/moocore-0.3.2.tar.gz"

    license("LGPL-2.1-or-later")

    version("0.3.2", sha256="118f546d27f93e814bf84cc8007ea8e0a2ec2b3e761fe4e54f864165c45e392d")

    depends_on("c", type="build")
    depends_on("py-setuptools@77.0.3:", type="build")
    depends_on("py-wheel", type="build")

    depends_on("python@3.10:", type=("build", "run"))
    depends_on("py-cffi@1.17.1:", type=("build", "run"))
    depends_on("py-numpy@1.24:", type=("build", "run"))
    depends_on("py-platformdirs", type=("build", "run"))
