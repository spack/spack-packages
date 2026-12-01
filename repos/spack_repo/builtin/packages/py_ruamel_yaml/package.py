# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyRuamelYaml(PythonPackage):
    """
    a YAML parser/emitter that supports roundtrip preservation of comments,
    seq/map flow style, and map key order
    """

    homepage = "https://sourceforge.net/p/ruamel-yaml/code/ci/default/tree"
    pypi = "ruamel.yaml/ruamel.yaml-0.16.10.tar.gz"

    maintainers("robertexternbrink")

    license("MIT")

    version("0.19.1", sha256="53eb66cd27849eff968ebf8f0bf61f46cdac2da1d1f3576dd4ccee9b25c31993")
    version("0.18.16", sha256="a6e587512f3c998b2225d68aa1f35111c29fad14aed561a26e73fab729ec5e5a")
    version("0.18.15", sha256="dbfca74b018c4c3fba0b9cc9ee33e53c371194a9000e694995e620490fd40700")
    version("0.17.32", sha256="ec939063761914e14542972a5cba6d33c23b0859ab6342f61cf070cfc600efc2")
    version("0.17.16", sha256="1a771fc92d3823682b7f0893ad56cb5a5c87c48e62b5399d6f42c8759a583b33")
    version("0.16.10", sha256="099c644a778bf72ffa00524f78dd0b6476bca94a1da344130f4bf3381ce5b954")
    version("0.16.5", sha256="412a6f5cfdc0525dee6a27c08f5415c7fd832a7afcb7a0ed7319628aed23d408")
    version("0.11.7", sha256="c89363e16c9eafb9354e55d757723efeff8682d05e56b0881450002ffb00a344")

    # from `supported` in __init__.py
    depends_on("python@3.9:", when="@0.18.17:", type=("build", "run"))
    depends_on("python@3.8:", when="@0.18.10:", type=("build", "run"))
    depends_on("python@3.7:", when="@0.17.22:", type=("build", "run"))
    # from ast import Str
    depends_on("python@:3.13", when="@:0.17", type=("build", "run"))
    # from setup.py
    depends_on("py-setuptools@28.7:", when="@0.17:", type="build")
    depends_on("py-setuptools", type="build")
    # from __init__.py
    depends_on(
        "py-ruamel-yaml-clib@0.2.7:",
        when="@0.17.23:0.18.16 ^python@:3.13",
        type=("build", "run"),
    )
    depends_on(
        "py-ruamel-yaml-clib@0.1.2:", when="@0.16:0.17.22 ^python@:3.8", type=("build", "run")
    )

    def url_for_version(self, version):
        name = "ruamel_yaml" if version >= Version("0.18.17") else "ruamel.yaml"
        return (
            f"https://files.pythonhosted.org/packages/source/r/ruamel.yaml/{name}-{version}.tar.gz"
        )

    @run_after("install")
    def fix_import_error(self):
        if str(self.spec["python"].version.up_to(1)) == "2":
            touch = which("touch", required=True)
            touch(join_path(python_purelib, "ruamel", "__init__.py"))
