# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyNose2(PythonPackage):
    """unittest2 with plugins, the succesor to nose"""

    homepage = "https://github.com/nose-devs/nose2"
    pypi = "nose2/nose2-0.9.1.tar.gz"

    license("BSD-2-Clause")

    version("0.16.0", sha256="19db5ad20e264501a8ee64e3e157a3766a5e744170e54ceecb4e5ca09b08655a")
    version("0.9.1", sha256="0ede156fd7974fa40893edeca0b709f402c0ccacd7b81b22e76f73c116d1b999")
    version("0.6.0", sha256="daa633e92a52e0db60ade7e105a2ba5cad7ac819f3608740dcfc6140b9fd0a94")

    depends_on("python@3.9:", type=("build", "run"), when="@0.16:")
    depends_on("py-setuptools", type="build")
    depends_on("py-six@1.7:", type=("build", "run"), when="@:0.11")
    depends_on("py-cov-core@1.12:", type=("build", "run"), when="@0.6.0:0.6.5")
    depends_on("py-coverage@4.4.1:", type=("build", "run"), when="@0.7.0:0.11")
