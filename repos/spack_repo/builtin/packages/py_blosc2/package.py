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

    maintainers("robertexternbrink")

    license("BSD-3-Clause")

    version("4.17.0", sha256="4eac188ba3fc6f27aa6ef70c4f5e8c50c05ef18c2630b4cc59b539a0ad7b9e9d")
    version("2.6.2", sha256="8ca29d9aa988b85318bd8a9b707a7a06c8d6604ae1304cae059170437ae4f53a")
    version("2.2.8", sha256="59065aac5e9b01b0e9f3825d8e7f69f64b59bbfab148a47c54e4115f62a97474")
    version("2.0.0", sha256="f19b0b3674f6c825b490f00d8264b0c540c2cdc11ec7e81178d38b83c57790a1")

    with when("@=4.17.0"):
        resource(
            name="miniexpr",
            url="https://github.com/Blosc/miniexpr/archive/64e5d180904f87513cead89cbb15bff09d065cab.tar.gz",
            sha256="af579078391c0d8ff49faddb85aa6af2bbe0468bb138e420db7a3c991071d974",
            placement={"": "miniexpr"},
        )
        resource(
            name="yyjson",
            url="https://github.com/ibireme/yyjson/archive/8b4a38dc994a110abaec8a400615567bd996105f.tar.gz",
            sha256="94e9c90f8f12d8329f2c0756782d21e5c278729023cd2c5fe47e323a35947ed6",
            placement={"": "yyjson"},
        )
        resource(
            name="sleef",
            url="https://github.com/shibatch/sleef/archive/7623d6cfa2712462880fa63a4d0f0b5f775d1a83.tar.gz",
            sha256="22affd077d1fa19f0052c39cfc14b8f2e1227da70dc7928e056bebca1d35ac53",
            placement={"": "sleef"},
        )
        resource(
            name="tinycc",
            url="https://github.com/Blosc/minicc/archive/ffbb8ebff5586b89f545826142a911a932b95315.tar.gz",
            sha256="472ad0c61b76e80fe64da09fda081ba4212a54468ec3650ad0c05370713c150d",
            placement={"": "tinycc"},
        )

    depends_on("c", type="build")
    depends_on("cxx", type="build")

    depends_on("python@3.9:3", when="@2.2:", type=("build", "link", "run"))
    depends_on("python@3.8:3", when="@2.0", type=("build", "link", "run"))
    depends_on("py-numpy@1.20.3:", type=("build", "link", "run"))
    depends_on("py-ndindex@1.4:", when="@2.2:", type=("build", "run"))
    depends_on("py-msgpack", type=("build", "run"))
    depends_on("py-py-cpuinfo", when="@2.2:2", type=("build", "run"))
    depends_on("c-blosc2", type="link")

    with when("@4.17:"):
        depends_on("python@3.11:", type=("build", "link", "run"))
        depends_on("c-blosc2@3.8:", type="link")
        depends_on("py-numpy@2.1:", type="build")
        depends_on("py-numpy@1.26:", type=("link", "run"))

        with default_args(type=("build", "run")):
            depends_on("py-pydantic")
            depends_on("py-httpx+http2")
            depends_on("py-rich")
            depends_on("py-threadpoolctl")

    with default_args(type="build"):
        depends_on("py-setuptools", when="@:2")
        depends_on("py-scikit-build", when="@:2")
        depends_on("py-scikit-build-core@0.11:", when="@4.17:")
        depends_on("py-cython@3:", when="@4.17:")
        depends_on("py-cython")
        depends_on("cmake@3.16.3:", when="@4.17:")
        depends_on("cmake@3.11:")
        depends_on("ninja")
        depends_on("pkgconfig")

    def setup_build_environment(self, env: EnvironmentModifications) -> None:
        uses_scikit_build_core = self.spec.satisfies("@4.17:")
        cmake_args = [
            *CMakeBuilder.std_args(self, generator="Ninja" if uses_scikit_build_core else None),
            CMakeBuilder.define("USE_SYSTEM_BLOSC2", True),
        ]
        # scikit-build does not want a CMAKE_INSTALL_PREFIX
        cmake_args = [arg for arg in cmake_args if "CMAKE_INSTALL_PREFIX" not in arg]
        if uses_scikit_build_core:
            cmake_args.append(CMakeBuilder.define("FETCHCONTENT_FULLY_DISCONNECTED", True))
            for name in ("miniexpr", "yyjson", "sleef", "tinycc"):
                cmake_args.append(
                    CMakeBuilder.define(
                        f"FETCHCONTENT_SOURCE_DIR_{name.upper()}",
                        join_path(self.stage.source_path, name),
                    )
                )
        env.set(
            "CMAKE_ARGS" if uses_scikit_build_core else "SKBUILD_CONFIGURE_OPTIONS",
            " ".join(shlex.quote(arg) for arg in cmake_args),
        )
