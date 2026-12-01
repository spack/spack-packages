# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class Libuser(AutotoolsPackage):
    """A user and group account administration library."""

    homepage = "https://pagure.io/libuser"
    url = "https://releases.pagure.org/libuser/libuser-0.62.tar.xz"

    maintainers("robertexternbrink")

    license("LGPL-2.0-or-later")

    version(
        "0.64",
        sha256="ea6094c72cb9e60a42fb53509dc98d124a340f1c9222783b503208adc16a0a8f",
        url="https://src.fedoraproject.org/repo/pkgs/libuser/libuser-0.64.tar.gz/sha512/8a2536f8f37538e60a4d0eb072c69d56d6d27d39a34078576b33b6eff55e60534b3fdee6432fe591a1bfbd521a6a447746e42756e34f77e369d057d79562f74b/libuser-0.64.tar.gz",
    )
    version("0.62", sha256="a58ff4fabb01a25043b142185a33eeea961109dd60d4b40b6a9df4fa3cace20b")
    version("0.61", sha256="0a114a52446e12781e2ffdf26f59df0d14e7809c7db5e551d3cf61c4e398751d")
    version("0.60", sha256="b1f73408ebfee79eb01a47c5879a2cdef6a00b75ee24870de7df1b816ff483eb")

    depends_on("c", type="build")  # generated

    depends_on("glib")
    depends_on("linux-pam")
    depends_on("popt")

    with when("@0.64:"):
        depends_on("autoconf", type="build")
        depends_on("automake", type="build")
        depends_on("bison", type="build")
        depends_on("diffutils", type="build")
        depends_on("gettext", type=("build", "link"))
        depends_on("gtk-doc", type="build")
        depends_on("libtool", type="build")
        depends_on("m4", type="build")
        depends_on("pkgconfig", type="build")
        depends_on("python@3:", type=("build", "run"))

    @run_before("autoreconf", when="@=0.64")
    def bootstrap_release(self):
        # The release archive retains the previous configure version.
        filter_file(
            r"^AC_INIT\(\[libuser\], \[0\.62\],",
            "AC_INIT([libuser], [0.64],",
            "configure.ac",
        )
        # Keep the installed manpage target and leave release archive docs to make dist.
        filter_file(
            r"^all: sgml/libuser\.txt sgml/libuser\.html$",
            "",
            "docs/Makefile.am",
        )
        sh = which("sh", required=True)
        sh("autogen.sh")

    def configure_args(self):
        if self.spec.satisfies("@0.64:"):
            return [f"PYTHON={self.spec['python'].prefix.bin.python3}"]
        return []

    def setup_run_environment(self, env: EnvironmentModifications) -> None:
        env.prepend_path("PATH", self.prefix.sbin)
