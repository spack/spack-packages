# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

import shlex

from spack_repo.builtin.build_systems.cmake import CMakeBuilder
from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyBlosc2(PythonPackage):
    """Python wrapper for the C-Blosc2 library."""

    homepage = "https://github.com/Blosc/python-blosc2"
    pypi = "blosc2/blosc2-2.2.8.tar.gz"

    license("BSD-3-Clause")

    version("4.18.0", sha256="62fae608a9cad586e2f1a1e9d6c02c62a458cb97ae848d6cb8eeff02db887e58")
    version("2.6.2", sha256="8ca29d9aa988b85318bd8a9b707a7a06c8d6604ae1304cae059170437ae4f53a")
    version("2.2.8", sha256="59065aac5e9b01b0e9f3825d8e7f69f64b59bbfab148a47c54e4115f62a97474")
    version("2.0.0", sha256="f19b0b3674f6c825b490f00d8264b0c540c2cdc11ec7e81178d38b83c57790a1")

    depends_on("c", type="build")
    depends_on("cxx", type="build")

    depends_on("python@3.11:", when="@4.4:", type=("build", "link", "run"))
    depends_on("python@3.9:3", when="@2.2:", type=("build", "link", "run"))
    depends_on("python@3.8:3", when="@2.0", type=("build", "link", "run"))
    depends_on("py-numpy@2.1:", when="@3.9.1:", type=("build", "link", "run"))
    depends_on("py-numpy@1.20.3:", type=("build", "link", "run"))
    depends_on("py-ndindex@1.4:", when="@2.2:", type=("build", "run"))
    depends_on("py-ndindex@1.8:", when="^py-numpy@2:", type=("build", "run"))
    depends_on("py-msgpack", type=("build", "run"))
    depends_on("py-numexpr@2.14.1:", when="@3.10.1:4.14", type=("build", "run"))
    depends_on("py-numexpr", when="@2.6:4.14", type=("build", "run"))
    depends_on("py-threadpoolctl", when="@4.2:", type=("build", "run"))
    depends_on("py-py-cpuinfo", when="@2.2:3", type=("build", "run"))
    depends_on("c-blosc2", type="link")
    depends_on("c-blosc2@3.8:", when="@4.16.1:", type="link")
    depends_on("c-blosc2@:2.21", when="@2.1:3.10", type="link")

    with default_args(type="build"):
        depends_on("py-scikit-build-core@0.11:", when="@4:")
        depends_on("py-scikit-build-core", when="@3:")
        depends_on("py-setuptools", when="@:2")
        depends_on("py-scikit-build", when="@:2")
        depends_on("py-cython@3:", when="@3:")
        depends_on("py-cython")
        depends_on("cmake@3.20:", when="@4.18:")
        depends_on("cmake@3.11:")
        depends_on("ninja")
        depends_on("pkgconfig")

    with when("@4.18.0"):
        resource(
            name="miniexpr",
            url="https://github.com/Blosc/miniexpr/archive/refs/tags/v0.4.0.tar.gz",
            sha256="211ef61cf06f8b03bf0d0a3f3b6eeaf290676229b4aef8aa177670b34ff37da2",
            placement="miniexpr",
        )
        resource(
            name="minicc",
            url="https://github.com/Blosc/minicc/archive/ffbb8ebff5586b89f545826142a911a932b95315.tar.gz",
            sha256="472ad0c61b76e80fe64da09fda081ba4212a54468ec3650ad0c05370713c150d",
            placement="tinycc",
        )
        resource(
            name="sleef",
            url="https://github.com/shibatch/sleef/archive/7623d6cfa2712462880fa63a4d0f0b5f775d1a83.tar.gz",
            sha256="22affd077d1fa19f0052c39cfc14b8f2e1227da70dc7928e056bebca1d35ac53",
            placement="sleef",
        )
        resource(
            name="yyjson",
            url="https://github.com/ibireme/yyjson/archive/refs/tags/0.12.0.tar.gz",
            sha256="b16246f617b2a136c78d73e5e2647c6f1de1313e46678062985bdcf1f40bb75d",
            placement="yyjson",
        )

    def config_settings(self, spec, prefix):
        if spec.satisfies("@:2"):
            return {}
        settings = {
            "cmake.define.USE_SYSTEM_BLOSC2": "ON",
            "cmake.define.CMAKE_INSTALL_RPATH_USE_LINK_PATH": "ON",
        }
        if spec.satisfies("@4.18:"):
            for dep in ("miniexpr", "tinycc", "sleef", "yyjson"):
                settings[f"cmake.define.FETCHCONTENT_SOURCE_DIR_{dep.upper()}"] = join_path(
                    self.stage.source_path, dep
                )
        return settings

    def setup_build_environment(self, env: EnvironmentModifications) -> None:
        if self.spec.satisfies("@3:"):
            return
        cmake_args = [*CMakeBuilder.std_args(self), CMakeBuilder.define("USE_SYSTEM_BLOSC2", True)]
        # scikit-build does not want a CMAKE_INSTALL_PREFIX
        cmake_args = [arg for arg in cmake_args if "CMAKE_INSTALL_PREFIX" not in arg]
        env.set("SKBUILD_CONFIGURE_OPTIONS", " ".join(shlex.quote(arg) for arg in cmake_args))
