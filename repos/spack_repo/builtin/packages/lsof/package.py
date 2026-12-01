# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.generic import Package

from spack.package import *


class Lsof(Package):
    """Lsof displays information about files open to Unix processes."""

    homepage = "https://people.freebsd.org/~abe/"
    url = "https://www.mirrorservice.org/sites/lsof.itap.purdue.edu/pub/tools/unix/lsof/lsof_4.91.tar.gz"
    list_url = "https://www.mirrorservice.org/sites/lsof.itap.purdue.edu/pub/tools/unix/lsof/OLD/"

    maintainers("robertexternbrink")

    license("custom")

    version(
        "4.99.7",
        sha256="4a10391aab0b8ce1f539e82a1966693b2a6cf225972a6504ebb7ec4fa71675de",
        url="https://github.com/lsof-org/lsof/releases/download/4.99.7/lsof-4.99.7.tar.gz",
    )
    version("4.91", sha256="3ca57887470fdf223a8e8aae4559cd3a26787bea93b94336c90ee8062e29e352")
    version("4.90", sha256="27794d3d6499fd5f0f08710b4518b33aed8a4580951d1adf27f6c25898685c9e")
    version("4.89", sha256="5d08da7ebe049c9d9a6472d6afb81aa5af54c4733a3f8822cbc22b57867633c9")

    depends_on("gmake", type="build")
    depends_on("c", type="build", when="@4.99.7:")
    depends_on("diffutils", type="build", when="@4.99.7:")
    depends_on("groff", type="build", when="@4.99.7:")
    depends_on("pkgconfig", type="build", when="@4.99.7:")
    depends_on("libtirpc", when="@4.99.7: platform=linux")

    def install(self, spec, prefix):
        if spec.satisfies("@4.99.7:"):
            args = [f"--prefix={prefix}"]
            if spec.satisfies("platform=linux"):
                args.append("--with-libtirpc")
            configure(*args)
            make()
            make("install")
            return

        tar = which("tar", required=True)
        tar("xf", "lsof_{0}_src.tar".format(self.version))

        with working_dir("lsof_{0}_src".format(self.version)):
            legacy_configure = Executable("./Configure")
            legacy_configure("-n", "linux")

            make()

            mkdir(prefix.bin)
            install("lsof", prefix.bin)
