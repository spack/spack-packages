# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyGunicorn(PythonPackage):
    """WSGI HTTP Server for UNIX"""

    homepage = "https://gunicorn.org"
    pypi = "gunicorn/gunicorn-20.1.0.tar.gz"

    maintainers("robertexternbrink")

    license("MIT")

    version("27.0.1", sha256="b1514965361c8b7e8107a80aa2a92636878df1ccfac6dd204a676426e04d9e3e")
    version("20.1.0", sha256="e0a968b5ba15f8a328fdfd7ab1fcb5af4470c28aaf7e55df02a99bc13138e6e8")

    depends_on("python@3.5:", type=("build", "run"))
    depends_on("python@3.10:", when="@24:", type=("build", "run"))
    depends_on("py-setuptools@3:", when="@:20", type=("build", "run"))
    depends_on("py-setuptools@61.2:", when="@22:", type="build")
