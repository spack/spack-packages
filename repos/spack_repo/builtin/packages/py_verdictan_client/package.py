# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyVerdictanClient(PythonPackage):
    """Python client for the Verdictan gateway and control-plane API."""

    homepage = "https://github.com/verdictan/sdk"
    pypi = "verdictan-client/verdictan_client-0.1.0.tar.gz"

    maintainers("dennisotugo")

    license("MIT")

    version("0.1.0", sha256="20338359f8dee6dc55e89c9d493681a97e472cb3fc695f38cbe27cefc50642fe")

    depends_on("python@3.10:", type=("build", "run"))
    depends_on("py-setuptools@77:", type="build")

    import_modules = ["verdictan"]
