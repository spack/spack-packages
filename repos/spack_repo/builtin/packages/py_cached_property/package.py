# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyCachedProperty(PythonPackage):
    """A decorator for caching properties in classes."""

    pypi = "cached-property/cached-property-1.5.1.tar.gz"

    maintainers("robertexternbrink")

    license("BSD-3-Clause")

    version(
        "2.0.1",
        sha256="484d617105e3ee0e4f1f58725e72a8ef9e93deee462222dbd51cd91230897641",
        url="https://files.pythonhosted.org/packages/source/c/cached-property/cached_property-2.0.1.tar.gz",
    )
    version("1.5.2", sha256="9fa5755838eecbb2d234c3aa390bd80fbd3ac6b6869109bfc1b499f7bd89a130")
    version("1.5.1", sha256="9217a59f14a5682da7c4b8829deadbfc194ac22e9908ccf7c8820234e80a1504")

    depends_on("python@3.8:", when="@2.0.1:", type=("build", "run"))
    depends_on("py-setuptools", type="build")
