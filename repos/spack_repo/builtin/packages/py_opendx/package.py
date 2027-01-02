# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyOpendx(PythonPackage):
    """Python 3 bindings for the OpenDX DXLink interface."""

    homepage = "https://github.com/GlazerMann/OpenDX/tree/main/py-opendx"
    url = "https://github.com/GlazerMann/OpenDX/releases/download/4.7.0/py_opendx-1.12.0.tar.gz"

    license("MIT")

    maintainers("GlazerMann")

    version("1.12.0", sha256="0b74f8ffbad0716c9da6c93648e2f9ef1ab35d80ad6c4326c57d8a1343162046")

    depends_on("c", type="build")
    depends_on("python@3.11:", type=("build", "link", "run"))
    depends_on("py-setuptools@77:", type="build")
    depends_on("swig@4.1:", type="build")
    depends_on("opendx-ng@4.7.0+x+shared", type=("build", "link", "run"))

    import_modules = ["DX", "DX.DXL", "DX._native", "DX.DXServer"]

    def setup_build_environment(self, env):
        dx = self.spec["opendx-ng"]
        dxroot = str(dx.prefix.dx)
        arch = Executable(dx.prefix.bin.dx)(
            "-whicharch", output=str, extra_env={"DXROOT": dxroot}
        ).strip()
        env.set("DXROOT", dxroot)
        env.set("DXLIBDIR", join_path(dxroot, f"lib_{arch}"))

    def test_dxlink_connection(self):
        """Start a headless executive and synchronize a DXLink command."""
        dx = self.spec["opendx-ng"].prefix
        python = self.spec["python"].command
        python(
            "-s",
            "-c",
            "import sys\n"
            "from DX.DXServer import DXServer\n"
            "server = DXServer()\n"
            "server.SetDXCommand(sys.argv[1])\n"
            "with server:\n"
            "    server.Send('Echo(42);')\n"
            "    server.Sync()\n",
            str(dx.bin.dx),
            extra_env={"DXROOT": str(dx.dx)},
            timeout=90,
        )
