# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyProgress(PythonPackage):
    """Easy progress reporting for Python"""

    homepage = "https://github.com/verigak/progress/"
    pypi = "progress/progress-1.4.tar.gz"

    maintainers("robertexternbrink")

    license("ISC")

    version("1.6.1", sha256="c1ba719f862ce885232a759eab47971fe74dfc7bb76ab8a51ef5940bad35086c")
    version("1.4", sha256="5e2f9da88ed8236a76fffbee3ceefd259589cf42dfbc2cec2877102189fae58a")

    depends_on("python@3.6:", when="@1.6.1:", type=("build", "run"))
    depends_on("py-setuptools", type="build")
    depends_on("py-setuptools@77.0.3:", when="@1.6.1:", type="build")
