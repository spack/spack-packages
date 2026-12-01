# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPathPy(PythonPackage):
    """A module wrapper for os.path"""

    homepage = "https://github.com/jaraco/path"
    pypi = "path.py/path.py-12.0.1.tar.gz"

    maintainers("robertexternbrink")

    license("MIT")

    version("17.1.1", sha256="2dfcbfec8b4d960f3469c52acf133113c2a8bf12ac7b98d629fa91af87248d42")
    version("12.0.1", sha256="9f2169633403aa0423f6ec000e8701dd1819526c62465f5043952f92527fea0f")
    version("5.2", sha256="9916ae9aa603ce7e131e4ac76c25bcdbf6208f8fe5cc565a5022b85dc9d7022c")

    depends_on("py-setuptools", type="build")
    depends_on("py-setuptools@77:", when="@17.1.1:", type="build")
    depends_on("py-setuptools-scm@3.4.1:+toml", when="@13.2:", type="build")
    depends_on("py-coherent-licensed", when="@17.1.1:", type="build")
    depends_on("python@3.9:", when="@17.1:", type=("build", "run"))

    def url_for_version(self, version):
        if version >= Version("13"):
            return f"https://files.pythonhosted.org/packages/source/p/path/path-{version}.tar.gz"
        elif version >= Version("7.6.1"):
            return "https://pypi.io/packages/source/p/path.py/path.py-{0}.tar.gz".format(version)
        else:
            return "https://github.com/jaraco/path.py/archive/{0}.tar.gz".format(version)
