# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyZipp(PythonPackage):
    """Backport of pathlib-compatible object wrapper for zip files."""

    homepage = "https://github.com/jaraco/zipp"
    pypi = "zipp/zipp-0.6.0.tar.gz"

    maintainers("robertexternbrink")

    license("MIT")

    version("4.1.2", sha256="cf474b90b07ea932637e17c6b9479de2b2882900b0d311bdaf4f5c000a15a97f")
    version("3.23.1", sha256="32120e378d32cd9714ad503c1d024619063ec28aad2248dc6672ad13edfa5110")
    version("3.23.0", sha256="a07157588a12518c9d4034df3fbbee09c814741a33ff63c05fa29d26a2404166")
    version("3.17.0", sha256="84e64a1c28cf7e91ed2078bb8cc8c259cb19b76942096c8d7b84947690cabaf0")
    version("3.8.1", sha256="05b45f1ee8f807d0cc928485ca40a07cb491cf092ff587c0df9cb1fd154848d2")
    version("3.6.0", sha256="71c644c5369f4a6e07636f0aa966270449561fcea2e3d6747b8d23efaa9d7832")
    version("0.6.0", sha256="3718b1cbcd963c7d4c5511a8240812904164b7f381b647143a89d3b98f9bcd8e")
    version("0.5.1", sha256="ca943a7e809cc12257001ccfb99e3563da9af99d52f261725e96dfe0f9275bc3")

    depends_on("python@3.10:", when="@4:", type=("build", "run"))
    depends_on("python@3.9:", when="@3.21:", type=("build", "run"))
    depends_on("python@3.8:", when="@3.16:", type=("build", "run"))
    # needed for spack bootstrap as spack itself supports python 3.6
    depends_on("python@3.7:", when="@3.8.1:", type=("build", "run"))
    depends_on("py-setuptools@77:", when="@3.22:", type="build")
    depends_on("py-setuptools@56:", when="@3.5.1:", type="build")
    depends_on("py-setuptools@34.4:", when="@0.3.3:", type="build")
    depends_on("py-setuptools-scm@3.4.1: +toml", when="@2.0.1:", type="build")
    depends_on("py-setuptools-scm@1.15.0:", type="build")
    depends_on("py-coherent-licensed", when="@3.22:", type="build")

    # Historical dependencies
    depends_on("py-more-itertools", type=("build", "run"), when="@0.6.0:2.1.0")

    # py-setuptools@61: supports PEP 621 which recommends the following syntax
    # license = { text = "MIT" }
    @when("^py-setuptools@61:")
    def patch(self):
        pyproject = "pyproject.toml"
        filter_file(r'license\s*=\s*"([^"]+)"', r'license = { text = "\1" }', pyproject)
