# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyFqdn(PythonPackage):
    """Validates fully-qualified domain names against RFC 1123, so that they
    are acceptable to modern bowsers."""

    homepage = "https://github.com/ypcrts/fqdn"
    pypi = "fqdn/fqdn-1.5.1.tar.gz"

    maintainers("robertexternbrink")

    license("MPL-2.0")

    version("1.6.0", sha256="e39bf62e2a9481aa2cb780554fdfd944dd8ee5f230eb831684d539cbafed8de2")
    version("1.5.1", sha256="105ed3677e767fb5ca086a0c1f4bb66ebc3c100be518f0e0d755d9eae164d89f")

    depends_on("py-setuptools@77:", when="@1.6:", type="build")
    depends_on("py-setuptools-scm@8:+toml", when="@1.6:", type="build")
    depends_on("py-setuptools", type="build")

    depends_on("py-cached-property@1.3:", when="^python@:3.7", type=("build", "run"))
