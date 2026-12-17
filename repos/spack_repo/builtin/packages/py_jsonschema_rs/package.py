# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyJsonschemaRs(PythonPackage):
    """A high-performance JSON Schema validator for Python."""

    homepage = "https://github.com/Stranger6667/jsonschema/tree/master/crates/jsonschema-py"
    pypi = "jsonschema_rs/jsonschema_rs-0.61.2.tar.gz"

    maintainers("ebagrenrut")

    license("MIT")

    version("0.66.1", sha256="dfa36efeda37415c61e5dde5bfe070ab74c93b52f0b3459f6ee1804959773450")
    version("0.65.0", sha256="2e5857a74a8f898614b0748b638a8f9e6efb7469fa6c12760ba1f987ed7c7547")
    version("0.63.1", sha256="e4f96dea00aea944636d77fb8d624a73bcfda541c4f068089724199d1d0e5f32")
    version("0.61.2", sha256="8ea236493450c013f095d5d4d9d3b8e56fa0153fb305107f9a7134ea16bcf56b")

    with default_args(type="build"):
        depends_on("py-maturin@1.12:1", when="@0.66:")
        depends_on("py-maturin@1.0:1")
        depends_on("rust@1.85:")

    depends_on("python@3.10:", type=("build", "run"))
