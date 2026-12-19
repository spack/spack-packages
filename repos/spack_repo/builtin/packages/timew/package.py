# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Timew(CMakePackage):
    """
    Timewarrior is Free and Open Source Software that tracks time from the
    command line.
    """

    homepage = "https://timewarrior.net/"
    url = "https://github.com/GothenburgBitFactory/timewarrior/releases/download/v1.7.1/timew-1.7.1.tar.gz"

    license("MIT", checked_by="taliaferro")

    version("1.9.1", sha256="7ad34f95c0d61d356df55149f9479f8d9aaec417e5f57f2a1cc76ae2f8a3171b")
    version("1.7.1", sha256="5e0817fbf092beff12598537c894ec1f34b0a21019f5a3001fe4e6d15c11bd94")

    depends_on("c", type="build")
    depends_on("cxx", type="build")  # generated

    @run_after("install")
    def install_completions(self):

        mkdirp(bash_completion_path(self.prefix))
        install("completion/timew-completion.bash", bash_completion_path(self.prefix) / "timew")

        if self.spec.satisfies("@1.8.0:"):
            mkdirp(zsh_completion_path(self.prefix))
            install("completion/timew.zsh", zsh_completion_path(self.prefix) / "_timew")

        mkdirp(fish_completion_path(self.prefix))
        install("completion/timew.fish", fish_completion_path(self.prefix))
