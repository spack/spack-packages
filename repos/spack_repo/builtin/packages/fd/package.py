# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cargo import CargoPackage

from spack.package import *


class Fd(CargoPackage):
    """fd is a program to find entries in your filesystem. It is a simple, fast
    and user-friendly alternative to the traditional 'find' command. While it
    does not aim to support all of find's powerful functionality, it provides
    sensible defaults for most use cases.
    """

    homepage = "https://github.com/sharkdp/fd"
    url = "https://github.com/sharkdp/fd/archive/refs/tags/v8.4.0.tar.gz"
    git = "https://github.com/sharkdp/fd.git"

    maintainers("alecbcs", "ashermancinelli")

    license("Apache-2.0 OR MIT")

    version("master", branch="master")
    version("10.5.2", sha256="8991b6504cac33c00528050622dfe3f2a0db1be1a6faf99f69b46d1a8f737dc5")
    version("10.4.2", sha256="3a7e027af8c8e91c196ac259c703d78cd55c364706ddafbc66d02c326e57a456")
    version("10.3.0", sha256="2edbc917a533053855d5b635dff368d65756ce6f82ddefd57b6c202622d791e9")
    version("10.2.0", sha256="73329fe24c53f0ca47cd0939256ca5c4644742cb7c14cf4114c8c9871336d342")
    version("10.1.0", sha256="ee4b2403388344ff60125c79ff25b7895a170e7960f243ba2b5d51d2c3712d97")
    version("9.0.0", sha256="306d7662994e06e23d25587246fa3fb1f528579e42a84f5128e75feec635a370")
    version("8.7.0", sha256="13da15f3197d58a54768aaad0099c80ad2e9756dd1b0c7df68c413ad2d5238c9")
    version("8.4.0", sha256="d0c2fc7ddbe74e3fd88bf5bb02e0f69078ee6d2aeea3d8df42f508543c9db05d")
    version("7.4.0", sha256="33570ba65e7f8b438746cb92bb9bc4a6030b482a0d50db37c830c4e315877537")

    depends_on("c", type="build")

    depends_on("rust@1.90.0:", type="build", when="@10.4.0:")
    depends_on("rust@1.77.2:", type="build", when="@10.0.0:")
    depends_on("rust@1.70.0:", type="build", when="@8.7.1:")
    depends_on("rust@1.64.0:", type="build", when="@8.7.0:")

    depends_on("gmake", type="build")

    @property
    def build_args(self):
        return ["--locked"] if self.spec.satisfies("@10.5:") else []

    @run_after("install")
    def install_completions(self):
        """Install shell completion files for bash, fish, and zsh."""
        fd = Executable(self.prefix.bin.fd)

        # Install bash completions
        mkdirp(bash_completion_path(self.prefix))
        with open(bash_completion_path(self.prefix) / "fd", "w") as file:
            fd("--gen-completions", "bash", output=file)

        # Install fish completions
        mkdirp(fish_completion_path(self.prefix))
        with open(fish_completion_path(self.prefix) / "fd.fish", "w") as file:
            fd("--gen-completions", "fish", output=file)

        # Install zsh completions
        mkdirp(zsh_completion_path(self.prefix))
        with open(zsh_completion_path(self.prefix) / "_fd", "w") as file:
            fd("--gen-completions", "zsh", output=file)
