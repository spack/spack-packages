# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyClickPlugins(PythonPackage):
    """An extension module for py-click to register external CLI
    commands via setuptools entry-points."""

    pypi = "click-plugins/click-plugins-1.0.4.tar.gz"

    maintainers("robertexternbrink")

    license("BSD-3-Clause")

    version(
        "1.1.1.2",
        sha256="d7af3984a99d243c131aa1a828331e7630f4a88a9741fd05c927b204bcf92261",
        url="https://files.pythonhosted.org/packages/source/c/click-plugins/click_plugins-1.1.1.2.tar.gz",
    )
    version("1.1.1", sha256="46ab999744a9d831159c3411bb0c79346d94a444df9a3a3742e9ed63645f264b")
    version("1.0.4", sha256="dfed74b5063546a137de99baaaf742b4de4337ad2b3e1df5ec7c8a256adc0847")

    depends_on("py-setuptools", type="build")
    depends_on("py-click@3.0:", type=("build", "run"))
    depends_on("py-click@4.0:", type=("build", "run"), when="@1.1.1:")
