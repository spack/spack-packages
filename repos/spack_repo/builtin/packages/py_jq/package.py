# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyJq(PythonPackage):
    """Python bindings for jq, a lightweight and flexible JSON processor.

    The source distribution bundles jq (1.8.2 for this release) and
    oniguruma and builds them statically into the extension module, so
    no system jq or oniguruma is needed."""

    homepage = "https://github.com/mwilliamson/jq.py"
    pypi = "jq/jq-1.12.0.tar.gz"

    maintainers("JoshuaSBrown")

    license("BSD-2-Clause")

    version("1.12.0", sha256="729b2d3418c8ca7dccfaa66b9fb7a98bec28474212650d27c5c04358ce26f55c")

    depends_on("c", type="build")

    # setup.py cythonizes jq.pyx. pyproject.toml pins cython==3.2.3 for isolated
    # builds, but Spack builds without isolation, so any Cython 3 should do.
    depends_on("py-cython@3:", type="build")
    depends_on("py-setuptools@43:", type="build")

    # The bundled jq and oniguruma are built with ./configure and make.
    depends_on("gmake", type="build")
