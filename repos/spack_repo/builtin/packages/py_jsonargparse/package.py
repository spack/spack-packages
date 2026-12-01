# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyJsonargparse(PythonPackage):
    """An extension to python's argparse which simplifies parsing of configuration options from
    command line arguments, json configuration files (yaml or jsonnet supersets), environment
    variables and hard-coded defaults.
    """

    homepage = "https://github.com/omni-us/jsonargparse"
    pypi = "jsonargparse/jsonargparse-4.19.0.tar.gz"

    maintainers("robertexternbrink")

    license("MIT")

    version("4.53.0", sha256="1777126997427bf3fa4b8da02eeded5250a1544d7b16496f82069e2bcaf9d17f")
    version("4.39.0", sha256="d72f9e84c251aeac6cd3cd5d91212f4a7c47be9a58e642dd3bce4b990543b360")
    version("4.35.0", sha256="815ecd190e4004d2ce69b184fe16915f8f81fd32ae3e479fa37fbb9b89130446")
    version("4.28.0", sha256="ac835a290ef18cc2a5309e6bfa8ada9c5d63f46ff18701583fc8f3e95314679c")
    version("4.27.5", sha256="88ad908387ea5c8285a48e7d94bfd025e6f536b0dbae616d755d701248ab85d9")
    version("4.25.0", sha256="4eaadae69c387a3d83a76b1eaf20ca98d5274d8637f180dca0754ce5405adb6b")
    version("4.19.0", sha256="63aa3c7bbdb219d0f254a5ae86f3d54384ebc1ffa905e776cc19283bc843787b")

    variant("jsonnet", default=False, description="Enable jsonnet features")
    variant("signatures", default=False, description="Enable signature features")

    depends_on("py-setuptools", type="build")
    depends_on("py-setuptools@77:", when="@4.48:", type="build")
    depends_on("python@3.9:", when="@4.41:", type=("build", "run"))
    depends_on("python@3.10:", when="@4.50:", type=("build", "run"))
    depends_on("py-pyyaml@3.13:", type=("build", "run"))

    with when("+jsonnet"), default_args(type=("build", "run")):
        depends_on("jsonnet@0.13:+python")
        depends_on("jsonnet@0.21:+python", when="@4.40:")

    with when("+signatures"), default_args(type=("build", "run")):
        depends_on("py-typing-extensions@3.10:", when="@4.25:4.49 ^python@:3.9")
        depends_on("py-typing-extensions@4.12:", when="@4.50: ^python@:3.10")
        depends_on("py-docstring-parser@0.15:")
        depends_on("py-docstring-parser@0.17:", when="@4.40.1:")
        depends_on("py-typeshed-client@2.1:")
        depends_on("py-typeshed-client@2.3:", when="@4.40:")
        depends_on("py-typeshed-client@2.8.2:", when="@4.40.1: ^python@3.9:")
