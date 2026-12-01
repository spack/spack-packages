# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyBeaker(PythonPackage):
    """Beaker is a web session and general caching library
    that includes WSGI middleware for use in web applications.
    """

    homepage = "https://beaker.readthedocs.io"
    pypi = "Beaker/Beaker-1.12.0.tar.gz"

    maintainers("robertexternbrink")

    license("BSD-3-Clause")

    version(
        "1.14.1",
        sha256="886f52a51810703fdbc0a3e54fca40886288ff530b2070582edce72bf1945447",
        url="https://files.pythonhosted.org/packages/83/6b/3cd3dcf40417e3be31a3a2257957144b0c058ffaf9ca32d2c83c85567cb6/beaker-1.14.1.tar.gz",
    )
    version("1.13.0", sha256="e956cd8a35ad5de1b5212c7bff8fc01e2b3d34ab92466d24684c666abb8c9c30")
    version("1.12.0", sha256="2d5f427e3b13259c98c934cab0e428fc1c18a4c4b94acbdae930df7e7f51d1ec")
    version("1.11.0", sha256="ad5d1c05027ee3be3a482ea39f8cb70339b41e5d6ace0cb861382754076d187e")

    depends_on("python@3.7:", type=("build", "run"))
    depends_on("py-setuptools", type="build")
    depends_on("python@3.8:", when="@1.14:", type=("build", "run"))
    depends_on("py-setuptools@61:", when="@1.14:", type="build")
