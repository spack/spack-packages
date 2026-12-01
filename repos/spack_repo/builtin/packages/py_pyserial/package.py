# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPyserial(PythonPackage):
    """Python Serial Port Extension"""

    homepage = "https://github.com/pyserial/pyserial"
    pypi = "pyserial/pyserial-3.1.1.tar.gz"

    maintainers("robertexternbrink")

    license("BSD-3-Clause")

    version("3.5", sha256="3c77e014170dfffbd816e6ffc205e9842efb10be9f58ec16d3e8675b4925cddb")
    version("3.1.1", sha256="d657051249ce3cbd0446bcfb2be07a435e1029da4d63f53ed9b4cdde7373364c")

    depends_on("py-setuptools", type="build")
