# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyHtml2text(PythonPackage):
    """Turn HTML into equivalent Markdown-structured text."""

    homepage = "https://github.com/Alir3z4/html2text/"
    pypi = "html2text/html2text-2016.9.19.tar.gz"

    maintainers("robertexternbrink")

    license("GPL-3.0-only")

    version("2025.4.15", sha256="948a645f8f0bc3abe7fd587019a2197a12436cd73d0d4908af95bfc8da337588")
    version("2016.9.19", sha256="554ef5fd6c6cf6e3e4f725a62a3e9ec86a0e4d33cd0928136d1c79dbeb7b2d55")

    depends_on("python@3.9:", when="@2025.4.15:", type=("build", "run"))
    depends_on("py-setuptools@61.2:", when="@2025.4.15:", type="build")
    depends_on("py-setuptools-scm@3.4.3:+toml", when="@2025.4.15:", type="build")
    depends_on("py-setuptools", type="build")
