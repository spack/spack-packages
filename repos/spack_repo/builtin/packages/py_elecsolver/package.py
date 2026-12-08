# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyElecsolver(PythonPackage):
    """Formalizes electric systems as linear problems for temporal and frequency-domain studies."""

    homepage = "https://github.com/williampiat3/ElecSolver"
    pypi = "ElecSolver/elecsolver-2.0.1.tar.gz"

    maintainers("williampiat3")
 
    version("2.2.2", sha256="76ececcbc00f336e664bf9933f7acfe7d95da38efe36f2b8e12381eb950f3e7b")
    version("2.2.1", sha256="49c2bc6d30b2bc969012e155c101e43134a0a74652458e2aff658f25df627c7d")
    version("2.2.0", sha256="dbd5ba1ce2fff58e28a154a725a4a5574eb2bbb3cca07dda15fce0363eeedc1f")
    version("2.1.0", sha256="17a33dd4d6f8551904baa55c840d561cff00dc046b4bf7e11bad7e69722c4faa")
    version("2.0.1", sha256="126b02e90e01405109ddd52255a43015d5e0e634945c46baa13c6d41d0e4e05e")

    depends_on("py-setuptools@80:", type="build")
    with default_args(type=("build", "run")):
        depends_on("python@3.9:")
        depends_on("py-numpy")
        depends_on("py-scipy")
        depends_on("py-networkx", when="@:2.1")

    # Optional/test deps
    depends_on("py-pytest", type="test")
    depends_on("py-python-mumps", type="test")
    depends_on("py-networkx", type="test", when="@2.2:")

    @run_after("install")
    @on_package_attributes(run_tests=True)
    def install_test(self):
        with working_dir(self.stage.source_path):
            python("-m", "pytest", "tests")
