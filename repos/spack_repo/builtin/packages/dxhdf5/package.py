# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class Dxhdf5(AutotoolsPackage):
    """HDF5 field and particle import modules for OpenDX."""

    homepage = "https://github.com/GlazerMann/OpenDX/tree/main/dxhdf5"
    url = "https://github.com/GlazerMann/OpenDX/releases/download/4.7.0/dxhdf5-4.7.0.tar.gz"

    maintainers("GlazerMann")

    version("4.7.0", sha256="d388dba85acf2727004e010d3e57bb4f80b5cfc9fdac6511596a886b90766963")

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("diffutils", type="build")
    depends_on("findutils", type="build")
    depends_on("opendx-ng@4.7.0", type=("build", "link", "run"))
    depends_on("hdf5@1.10:+cxx+shared")

    def flag_handler(self, name, flags):
        # OpenDX 4.7.0 defines byte in dxconfig.h, conflicting with std::byte.
        if name == "cxxflags":
            flags.append("-std=gnu++14")
        return flags, None, None

    def configure_args(self):
        dx = self.spec["opendx-ng"]
        hdf5 = self.spec["hdf5"]
        return [
            f"--with-dxroot={dx.prefix.dx}",
            f"DXEXEC={dx.prefix.bin.dx}",
            f"HDF5_CPPFLAGS={hdf5.headers.cpp_flags}",
            f"HDF5_LIBS={self.spec['hdf5:cxx'].libs.ld_flags}",
            # 4.7.0 forces a static convenience library into a loadable module.
            "--with-pic",
            "--enable-shared",
            "--disable-static",
        ]

    def test_hdf5_import(self):
        """Load the installed dxhdf5 module and read its bundled example."""
        dx = self.spec["opendx-ng"]
        dxroot = str(dx.prefix.dx)
        arch = Executable(dx.prefix.bin.dx)(
            "-whicharch", output=str, extra_env={"DXROOT": dxroot}
        ).strip()
        mdf = join_path(self.prefix, f"modules_{arch}", "dxhdf5.mdf")
        samples = join_path(self.prefix, "samples", "moduleTryOut")
        executable = join_path(dxroot, f"bin_{arch}", "dxexec")
        with open("hdf5-smoke.net", "w") as script:
            script.write(
                'field = ImportHDF5Field("ImportHDF5FieldUsage.h5", NULL, {0 0 0}, {1 1 1});\n'
            )
            script.write('data = Extract(field, "data");\n')
            script.write('Echo("OPEN_DX_HDF5_RESULT", data);\n')
        output = Executable(executable)(
            "-p",
            "1",
            "-M",
            "128",
            "-F",
            mdf,
            input="hdf5-smoke.net",
            output=str,
            error=str,
            extra_env={"DXROOT": dxroot, "DXEXECROOT": dxroot, "DXDATA": samples},
        )
        assert any(
            "OPEN_DX_HDF5_RESULT" in line and "NULL" not in line for line in output.splitlines()
        ), output

    def test_species_launcher(self):
        """Load particle positions via the installed launcher and its own MDF."""
        dxroot = str(self.spec["opendx-ng"].prefix.dx)
        samples = join_path(self.prefix, "samples", "moduleTryOut")
        with open("species-smoke.net", "w") as script:
            script.write('p = ImportHDF5Species("ImportHDF5SpeciesUsage.h5");\n')
            script.write('pos = Extract(p, "positions");\n')
            script.write('Echo("DX_PARTICLES", pos);\nquit\n')
        output = Executable(self.prefix.bin.dxhdf5)(
            "-processors",
            "1",
            "-script",
            input="species-smoke.net",
            output=str,
            error=str,
            extra_env={"DXROOT": dxroot, "DXEXECROOT": dxroot, "DXDATA": samples},
            timeout=90,
        )
        assert any(
            "DX_PARTICLES" in line and "NULL" not in line and any(c.isdigit() for c in line)
            for line in output.splitlines()
        ), output
