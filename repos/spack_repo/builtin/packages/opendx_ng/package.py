# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

import os

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage
from spack_repo.builtin.build_systems.python import PythonPipBuilder

from spack.package import *


class OpendxNg(AutotoolsPackage):
    """An independently maintained, modernized fork of IBM Open Visualization
    Data Explorer for scientific data visualization.

    This package uses the GlazerMann/OpenDX project; the legacy opendx
    package uses the Mwoolsey/OpenDX repository.
    """

    homepage = "https://github.com/GlazerMann/OpenDX"
    url = "https://github.com/GlazerMann/OpenDX/releases/download/4.7.0/dx-4.7.0.tar.gz"
    list_url = "https://github.com/GlazerMann/OpenDX/releases"

    version("4.7.0", sha256="5c1381a6af18f7b070b073faa62571c4e973dc7aa0db24a3e682a3af600bd092")

    variant("x", default=True, description="Build the X11/Motif interface and GLX renderer")
    variant("shared", default=False, description="Build shared libraries instead of static ones")
    variant("tiff", default=False, description="Enable TIFF image support")
    variant("netcdf", default=False, description="Enable NetCDF import")
    variant("python", default=False, description="Install the Python bindings for DXLink")
    variant("hdf5", default=False, description="Install the dxhdf5 import modules and launcher")

    requires("+x+shared", when="+python", msg="The Python bindings require shared DXLink")

    resource(
        name="py-opendx",
        url="https://github.com/GlazerMann/OpenDX/releases/download/4.7.0/py_opendx-1.12.0.tar.gz",
        sha256="0b74f8ffbad0716c9da6c93648e2f9ef1ab35d80ad6c4326c57d8a1343162046",
        placement="py-opendx",
        when="+python",
    )
    resource(
        name="dxhdf5",
        url="https://github.com/GlazerMann/OpenDX/releases/download/4.7.0/dxhdf5-4.7.0.tar.gz",
        sha256="d388dba85acf2727004e010d3e57bb4f80b5cfc9fdac6511596a886b90766963",
        placement="dxhdf5",
        when="+hdf5",
    )

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("bison", type="build")
    depends_on("flex", type="build")
    depends_on("pkgconfig", type="build", when="+tiff")
    depends_on("pkgconfig", type="build", when="+netcdf")

    with when("+x"):
        depends_on("giflib@5.1:")
        depends_on("glx")
        depends_on("glu")
        depends_on("libice")
        depends_on("libsm")
        depends_on("libx11")
        depends_on("libxext")
        depends_on("libxinerama")
        depends_on("libxmu")
        depends_on("libxpm")
        depends_on("libxt")
        depends_on("motif")

    depends_on("libtiff", when="+tiff")
    depends_on("netcdf-c", when="+netcdf")
    depends_on("hdf5@1.10:+cxx+shared", when="+hdf5")

    with when("+python"):
        extends("python@3.11:", type=("build", "link", "run"))
        depends_on("py-pip", type="build")
        depends_on("py-setuptools@77:", type="build")
        depends_on("swig@4.1:", type="build")

    def configure_args(self):
        args = [
            "--without-cdf",
            "--without-hdf",
            "--without-javadx",
            "--without-magick",
            "--disable-static" if "+shared" in self.spec else "--enable-static",
        ]
        args += self.enable_or_disable("shared")
        for variant in ("x", "tiff", "netcdf"):
            args += self.with_or_without(variant)
        if "~x" in self.spec:
            # The optional native help GIF probe also runs in headless builds.
            args.append("ac_cv_header_gif_lib_h=no")
        return args

    @run_after("configure")
    def check_requested_formats(self):
        # OpenDX falls back to a build without these formats if a probe fails.
        with open(join_path(self.stage.source_path, "include", "dxconfig.h")) as config:
            macros = set(config.read().splitlines())
        for variant, macro in (("tiff", "HAVE_LIBTIFF"), ("netcdf", "HAVE_LIBNETCDF")):
            if f"+{variant}" in self.spec and f"#define {macro} 1" not in macros:
                raise InstallError(f"OpenDX did not detect the library required by +{variant}")

    def setup_run_environment(self, env):
        env.set("DXROOT", self.prefix.dx)
        if "+python" in self.spec:
            env.prepend_path("PYTHONPATH", self._python_site_packages)

    @property
    def _python_site_packages(self):
        python, *_ = self.spec.dependencies("python-venv") or self.spec.dependencies("python")
        return join_path(self.prefix, python.package.platlib)

    @property
    def _dx_arch(self):
        dx = Executable(self.prefix.bin.dx)
        return dx("-whicharch", output=str, extra_env={"DXROOT": str(self.prefix.dx)}).strip()

    @run_after("install", when="+python")
    def install_python_bindings(self):
        dx_env = {
            "DXROOT": str(self.prefix.dx),
            "DXLIBDIR": join_path(self.prefix.dx, f"lib_{self._dx_arch}"),
        }
        source = join_path(self.stage.source_path, "py-opendx")
        self.spec["python"].command(
            "-m",
            "pip",
            *PythonPipBuilder.std_args(),
            f"--prefix={self.prefix}",
            source,
            extra_env=dx_env,
        )

    @run_after("install", when="+hdf5")
    def install_hdf5_modules(self):
        hdf5 = self.spec["hdf5"]
        source = join_path(self.stage.source_path, "dxhdf5")
        # The installed OpenDX headers define byte, which clashes with std::byte in C++17.
        cxxflags = os.environ.get("CXXFLAGS", "")
        with working_dir(source):
            Executable("./configure")(
                f"--prefix={self.prefix}",
                f"--with-dxroot={self.prefix.dx}",
                f"DXEXEC={self.prefix.bin.dx}",
                f"HDF5_CPPFLAGS={hdf5.headers.cpp_flags}",
                f"HDF5_LIBS={self.spec['hdf5:cxx'].libs.ld_flags}",
                f"CXXFLAGS={cxxflags} -std=gnu++14",
                "--enable-shared",
                "--disable-static",
            )
            make()
            make("install")

    def _dx_executive(self, *args, input_file=None, extra_env=None):
        env = dict(extra_env or {})
        env.update(DXROOT=str(self.prefix.dx), DXEXECROOT=str(self.prefix.dx))
        executable = join_path(self.prefix.dx, f"bin_{self._dx_arch}", "dxexec")
        return Executable(executable)(
            *args, input=input_file, output=str, error=str, extra_env=env
        )

    def test_executive_version(self):
        """Check that the installed executive runs without an X server."""
        output = self._dx_executive("-v")
        assert "Open Visualization Data Explorer Executive, version" in output, output

    def test_python_bindings(self):
        """Import the installed DXLink extension with the selected Python."""
        if "~python" in self.spec:
            raise SkipTest("OpenDX was built without Python bindings")
        self.spec["python"].command(
            "-c",
            "from DX import DXL, _native; from DX.DXServer import DXServer",
            extra_env={"PYTHONPATH": self._python_site_packages},
        )

    def test_hdf5_import(self):
        """Load the installed dxhdf5 module and read its bundled example."""
        if "~hdf5" in self.spec:
            raise SkipTest("OpenDX was built without dxhdf5")
        mdf = join_path(self.prefix, f"modules_{self._dx_arch}", "dxhdf5.mdf")
        samples = join_path(self.prefix, "samples", "moduleTryOut")
        with open("hdf5-smoke.net", "w") as script:
            script.write(
                'field = ImportHDF5Field("ImportHDF5FieldUsage.h5", NULL, {0 0 0}, {1 1 1});\n'
            )
            script.write('data = Extract(field, "data");\n')
            script.write('Echo("OPEN_DX_HDF5_RESULT", data);\n')
        output = self._dx_executive(
            "-p",
            "1",
            "-M",
            "128",
            "-F",
            mdf,
            input_file="hdf5-smoke.net",
            extra_env={"DXDATA": samples},
        )
        assert any(
            "OPEN_DX_HDF5_RESULT" in line and "NULL" not in line for line in output.splitlines()
        ), output
