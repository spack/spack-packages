# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyWebencodings(PythonPackage):
    """This is a Python implementation of the WHATWG Encoding standard."""

    homepage = "https://github.com/gsnedders/python-webencodings"
    pypi = "webencodings/webencodings-0.5.1.tar.gz"

    maintainers("robertexternbrink")

    license("BSD-2-Clause")

    version("0.6.1", sha256="565f9ad031c702dae404e27a099e3e09186a3ab1b9520f06d215502b651fd910")
    version("0.5.1", sha256="b36a1c245f2d304965eb4e0a82848379241dc04b865afcc4aab16748587e1923")

    depends_on("py-setuptools", when="@:0.5", type="build")
    depends_on("py-flit-core@3.2:4", when="@0.6:", type="build")
    depends_on("python@3.10:", when="@0.6:", type=("build", "run"))
    depends_on("python@2.6:2.8,3.3:", type=("build", "run"))
