# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyAboutTime(PythonPackage):
    """A cool helper for tracking time and throughput of
    code blocks, with beautiful human friendly renditions."""

    homepage = "https://github.com/rsalmei/about-time"
    pypi = "about-time/about-time-4.1.0.tar.gz"

    maintainers("robertexternbrink")

    license("MIT")

    version(
        "4.2.2",
        sha256="3562885d528d66a40e02be0bc0e893920e2396a9f4b632eb9148e0c8ff47078f",
        url="https://files.pythonhosted.org/packages/source/a/about-time/about_time-4.2.2.tar.gz",
    )
    version("4.2.1", sha256="6a538862d33ce67d997429d14998310e1dbfda6cb7d9bbfbf799c4709847fece")
    version("4.1.0", sha256="963b1f3739b0c9732eb205031762b76f1291d89b5d0c8220a8d5b154e32ce650")
    version("3.1.1", sha256="586b329450c9387d1ae8c42d2db4f5b4c57a54508d0f1b7bb00322ffd5ce9f9b")

    depends_on("python@3.7:3", type=("build", "run"), when="@4:")
    depends_on("python@3.8:3", when="@4.2.2:", type=("build", "run"))
    depends_on("py-setuptools", type="build")
    depends_on("py-setuptools@75.3:75", when="@4.2.2:", type="build")
