# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyTestrepository(PythonPackage):
    """A repository of test results."""

    homepage = "https://launchpad.net/testrepository"
    pypi = "testrepository/testrepository-0.0.20.tar.gz"

    license("Apache-2.0")

    version("0.0.22", sha256="3f6393c9e846d90c56a83c43fb6b803ca11ec4c6efbe53c94ce5b5c62aac3713")
    version("0.0.20", sha256="752449bc98c20253ec4611c40564aea93d435a5bf3ff672208e01cc10e5858eb")

    depends_on("py-hatchling", type="build", when="@0.0.21:")
    depends_on("py-hatch-vcs", type="build", when="@0.0.21:")
    depends_on("py-setuptools@61:", type="build", when="@0.0.21:")
    depends_on("py-setuptools", type="build")
    depends_on("py-fixtures", type=("build", "run"))
    depends_on("py-iso8601", type=("build", "run"), when="@0.0.21:")
    depends_on("py-python-subunit@1:", type=("build", "run"), when="@0.0.21:")
    depends_on("py-python-subunit@0.0.18:", type=("build", "run"))
    depends_on("py-testtools@0.9.30:", type=("build", "run"))
