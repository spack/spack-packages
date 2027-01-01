# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyDwccheck(PythonPackage):
    """Pre-flight check a Darwin Core occurrence file locally before upload to GBIF."""

    homepage = "https://github.com/RakTikoo/dwccheck"
    pypi = "dwccheck/dwccheck-0.2.0.tar.gz"

    license("MIT", checked_by="RakTikoo")
    maintainers("RakTikoo")

    version("0.2.0", sha256="1be2e109f0f5654e59ed54a04fd49475f30eeae08f1512022029d569ba025b8a")

    depends_on("python@3.10:", type=("build", "run"))
    depends_on("py-setuptools@61:", type="build")
