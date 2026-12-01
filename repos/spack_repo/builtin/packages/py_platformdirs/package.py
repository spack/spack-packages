# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems import python
from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPlatformdirs(PythonPackage):
    """A small Python module for determining appropriate
    platform-specific dirs, e.g. a "user data dir" """

    homepage = "https://github.com/platformdirs/platformdirs"
    pypi = "platformdirs/platformdirs-2.4.0.tar.gz"

    maintainers("robertexternbrink")

    license("MIT")

    version("4.14.9", sha256="c6b188e03ffd4dfe1bf8c4bcb47cd94711af244a9852dbff60297bd753684d5d")
    version("4.14.0", sha256="83f009c1e8c5fc36869b5171755b291887bd2cade7965233cdfabd23d754720b")
    version("4.13.0", sha256="1aa0b0d3f224c1f07c295121e312a5a24a180d6ae5a8425ea1784b3e3863e9c0")
    version("4.10.0", sha256="31e761a6a0ca04faf7353ea759bdba55652be214725111e5aac52dfa29d4bef7")
    version("4.9.6", sha256="3bfa75b0ad0db84096ae777218481852c0ebc6c727b3168c1b9e0118e458cf0a")
    version("4.4.0", sha256="ca753cf4d81dc309bc67b0ea38fd15dc97bc30ce419a7f58d13eb3bf14c4febf")
    version("3.10.0", sha256="b45696dab2d7cc691a3226759c0d3b00c47c8b6e293d96f6436f733303f77f6d")
    version("3.5.3", sha256="e48fabd87db8f3a7df7150a4a5ea22c546ee8bc39bc2473244730d4b56d2cc4e")
    version("3.5.0", sha256="7954a68d0ba23558d753f73437c55f89027cf8f5108c19844d4b82e5af396335")
    version("3.1.1", sha256="024996549ee88ec1a9aa99ff7f8fc819bb59e2c3477b410d90a16d32d6e707aa")
    version("2.5.2", sha256="58c8abb07dcb441e6ee4b11d8df0ac856038f944ab98b7be6b27b2a3c7feef19")
    version("2.4.1", sha256="440633ddfebcc36264232365d7840a970e75e1018d15b4327d11f91909045fda")
    version("2.4.0", sha256="367a5e80b3d04d2428ffa76d33f124cf11e8fff2acdaa9b43d545f5c7d661ef2")
    version("2.3.0", sha256="15b056538719b1c94bdaccb29e5f81879c7f7f0f4a153f46086d155dffcd4f0f")

    variant(
        "wheel",
        default=False,
        sticky=True,
        description="Install from wheel (required for bootstrapping Spack)",
    )

    with default_args(type="build"):
        depends_on("py-python-sbom@0.1.2: build_backend=hatch", when="@4.14.6: ~wheel")
        depends_on("py-hatch-fancy-pypi-readme@25.1:", when="@4.13.6:")

        depends_on("py-hatch-vcs@0.5:", when="@4.5:")
        depends_on("py-hatch-vcs@0.4:", when="@4.2:")
        depends_on("py-hatch-vcs@0.3:", when="@3:")
        depends_on("py-hatch-vcs", when="@2.5.2:")

        depends_on("py-hatchling@1.29:", when="@4.9.4:")
        depends_on("py-hatchling@1.27:", when="@4.3.7:")
        depends_on("py-hatchling@1.17.1:", when="@3.10:")
        depends_on("py-hatchling@1.17:", when="@3.5.2:")
        depends_on("py-hatchling@1.14:", when="@3.3:")
        depends_on("py-hatchling@1.12.2:", when="@3:")
        depends_on("py-hatchling@0.22.0:", when="@2.5.2:")

        # Historical dependencies
        depends_on("py-setuptools@44:", when="@:2.5.1")
        depends_on("py-setuptools-scm@5:+toml", when="@:2.5.1")

    with default_args(type=("build", "run")):
        depends_on("python@3.11:", when="@4.13:")
        depends_on("python@3.10:", when="@4.5:")
        depends_on("python@3.9:", when="@4.3.7:")
        depends_on("python@3.7:", when="@2.4.1:")

        # Historical dependencies
        with when("@:4.0 ^python@:3.7"):
            depends_on("py-typing-extensions@4.7.1:", when="@3.10:")
            depends_on("py-typing-extensions@4.6.3:", when="@3.5.2:")
            depends_on("py-typing-extensions@4.5:", when="@3.2:")
            depends_on("py-typing-extensions@4.4:", when="@3:")


class PythonPipBuilder(python.PythonPipBuilder):
    @when("+wheel")
    def install(self, pkg, spec, prefix):
        args = list(filter(lambda x: x != "--no-index", self.std_args()))
        args += [f"--prefix={prefix}", self.spec.format("platformdirs=={version}")]
        pip(*args)
