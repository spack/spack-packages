# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyStdlibList(PythonPackage):
    """This package includes lists of all of the standard libraries
    for Python, along with the code for scraping the official Python
    docs to get said lists."""

    pypi = "stdlib-list/stdlib_list-0.12.0.tar.gz"

    license("MIT")

    version("0.12.0", sha256="517824f27ee89e591d8ae7c1dd9ff34f672eae50ee886ea31bb8816d77535675")
    version("0.6.0", sha256="133cc99104f5a4e1604dc88ebb393529bd4c2b99ae7e10d46c0b596f3c67c3f0")

    with default_args(type="build"):
        depends_on("py-flit-core@3.2:", when="@0.9:")
        depends_on("py-flit-core@:3", when="@0.9:0.12")
        depends_on("py-setuptools", when="@:0.8")

    with default_args(type=("build", "run")):
        depends_on("python@3.9:", when="@0.11:")
        # Every release has module lists up to a certain Python version
        depends_on("python@:3.14", when="@:0.12")
        depends_on("python@:3.8", when="@:0.6")

    def url_for_version(self, version):
        name = "stdlib_list" if version >= Version("0.9.0") else "stdlib-list"
        url = "https://files.pythonhosted.org/packages/source/s/stdlib-list/{0}-{1}.tar.gz"
        return url.format(name, version)
