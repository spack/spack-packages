# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyRequestsNtlm(PythonPackage):
    """This package allows for HTTP NTLM authentication using the requests library."""

    homepage = "https://github.com/requests/requests-ntlm"
    pypi = "requests_ntlm/requests_ntlm-1.1.0.tar.gz"

    maintainers("robertexternbrink")

    license("ISC")

    version("1.3.0", sha256="b29cc2462623dffdf9b88c43e180ccb735b4007228a542220e882c58ae56c668")
    version("1.1.0", sha256="9189c92e8c61ae91402a64b972c4802b2457ce6a799d658256ebf084d5c7eb71")

    depends_on("python@3.7:", when="@1.2:", type=("build", "run"))
    depends_on("python@3.8:", when="@1.3:", type=("build", "run"))
    depends_on("py-setuptools@42:", when="@1.2:", type="build")
    depends_on("py-setuptools", type="build")
    depends_on("py-requests@2.0.0:", type=("build", "run"))
    depends_on("py-ntlm-auth@1.0.2:", when="@:1.1", type=("build", "run"))
    depends_on("py-pyspnego@0.1.6:", when="@1.2:", type=("build", "run"))
    depends_on("py-pyspnego@0.4:", when="@1.3:", type=("build", "run"))
    depends_on("py-cryptography@1.3:", type=("build", "run"))
