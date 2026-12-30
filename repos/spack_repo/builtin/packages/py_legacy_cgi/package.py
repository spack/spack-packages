# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyLegacyCgi(PythonPackage):
    """The cgi and cgitb modules removed from Python's standard library."""

    homepage = "https://github.com/jackrosenthal/legacy-cgi"
    pypi = "legacy-cgi/legacy_cgi-2.6.4.tar.gz"

    license("PSF-2.0")

    version("2.6.4", sha256="abb9dfc7835772f7c9317977c63253fd22a7484b5c9bbcdca60a29dcce97c577")

    depends_on("python@3.8:", type=("build", "run"))
    depends_on("py-hatchling", type="build")
