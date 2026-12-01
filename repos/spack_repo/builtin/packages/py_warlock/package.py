# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyWarlock(PythonPackage):
    """Self-validating Python objects using JSON schema"""

    homepage = "https://github.com/bcwaldon/warlock"
    url = "https://github.com/bcwaldon/warlock/archive/1.3.3.tar.gz"

    maintainers("robertexternbrink")

    license("Apache-2.0")

    version(
        "2.1.0",
        sha256="82319ba017341e7fcdc81efc2be9dd2f8237a0da07c71476b5425651b317b1c9",
        url="https://files.pythonhosted.org/packages/source/w/warlock/warlock-2.1.0.tar.gz",
    )
    version("1.3.3", sha256="b77e4977d5dc54d47f88cbcc9ab2d716f5f10171d123138785dad96aeb2858d0")

    depends_on("py-setuptools", when="@:1", type="build")
    depends_on("py-flit-core@3.2:3", when="@2.1:", type="build")
    depends_on("python@3.9:", when="@2.1:", type=("build", "run"))
    depends_on("py-jsonschema@0.7:3", when="@:1", type=("build", "run"))
    depends_on("py-jsonschema@4", when="@2.1:", type=("build", "run"))
    depends_on("py-jsonpatch@0.10:1", when="@:1", type=("build", "run"))
    depends_on("py-jsonpatch@1", when="@2.1:", type=("build", "run"))
    depends_on("py-six@1:", when="@:1", type=("build", "run"))
