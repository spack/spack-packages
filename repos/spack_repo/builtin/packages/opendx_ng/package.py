# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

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

    maintainers("GlazerMann")

    version("4.7.0", sha256="5c1381a6af18f7b070b073faa62571c4e973dc7aa0db24a3e682a3af600bd092")

    variant("x", default=True, description="Build the X11/Motif interface and GLX renderer")
    variant("shared", default=False, description="Build shared libraries instead of static ones")
    variant("tiff", default=False, description="Enable TIFF image support")
    variant("netcdf", default=False, description="Enable NetCDF import")

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("binutils", type=("build", "test"), when="~shared")
    depends_on("bison", type="build")
    depends_on("diffutils", type="build")
    depends_on("findutils", type="build")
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

    @property
    def _dx_arch(self):
        dx = Executable(self.prefix.bin.dx)
        return dx("-whicharch", output=str, extra_env={"DXROOT": str(self.prefix.dx)}).strip()

    def test_executive_version(self):
        """Check that the installed executive runs without an X server."""
        executable = join_path(self.prefix.dx, f"bin_{self._dx_arch}", "dxexec")
        output = Executable(executable)(
            "-v",
            output=str,
            error=str,
            extra_env={"DXROOT": str(self.prefix.dx), "DXEXECROOT": str(self.prefix.dx)},
        )
        assert "Open Visualization Data Explorer Executive, version" in output, output

    @run_after("install", when="~shared")
    def check_static_libraries(self):
        """Reject incomplete static libraries even when tests are not requested."""
        directory = join_path(self.prefix.dx, f"lib_{self._dx_arch}")
        ar = Executable(self.spec["binutils"].prefix.bin.ar)
        for name in ("libDX.a", "libDXcallm.a"):
            archive = join_path(directory, name)
            members = ar("t", archive, output=str).splitlines()
            if not any(member.endswith((".o", ".obj")) for member in members):
                raise InstallError(f"OpenDX static archive has no object files: {archive}")

    def test_static_libraries(self):
        """Check that libtool did not silently produce empty static archives."""
        if "+shared" in self.spec:
            raise SkipTest("OpenDX was built with shared libraries only")
        self.check_static_libraries()
