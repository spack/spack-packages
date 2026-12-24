# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage

from spack.package import *


class Raspa2(AutotoolsPackage):
    """RASPA2 is a general-purpose classical molecular simulation package for
    simulating adsorption and diffusion of molecules in flexible nanoporous
    materials."""

    homepage = "https://iraspa.org/raspa/"
    url = "https://github.com/iRASPA/RASPA2/archive/refs/tags/v2.0.51.tar.gz"
    git = "https://github.com/iRASPA/RASPA2.git"

    maintainers("CISSSCO")

    license("MIT", checked_by="CISSSCO")

    version("2.0.51", sha256="542a9a48193c6265ec67e1f2b516d8841a7319243c011e0eb816637239ac1afc")
    version("2.0.50", sha256="e831ea5325713b33333dd7cf89f5587386922a250b16fa7ec4d1eee3a53a29dd")
    version("2.0.49", sha256="732ed7c229c7a5a700f308b54f80024832df0fef3adcaacaaca6b368ae4cd8be")

    variant("lapack", default=True, description="Enable BLAS and LAPACK support")
    variant("fftw", default=True, description="Enable FFTW3 support")

    depends_on("c", type="build")
    depends_on("autoconf", type="build")
    depends_on("automake", type="build")
    depends_on("libtool", type="build")
    depends_on("m4", type="build")

    depends_on("blas", when="+lapack")
    depends_on("lapack", when="+lapack")
    depends_on("fftw-api@3:", when="+fftw")

    @run_before("autoreconf")
    def create_m4_dir(self):
        mkdirp("m4")

    def setup_build_environment(self, env: EnvironmentModifications) -> None:
        if self.spec.satisfies("+lapack"):
            env.append_flags("LIBS", self.spec["lapack"].libs.ld_flags)
            env.append_flags("LIBS", self.spec["blas"].libs.ld_flags)
        if self.spec.satisfies("+fftw"):
            env.append_flags("CPPFLAGS", self.spec["fftw-api"].headers.cpp_flags)
            env.append_flags("LIBS", self.spec["fftw-api"].libs.ld_flags)

    def configure_args(self):
        args = []
        if not self.spec.satisfies("+lapack"):
            args.extend(["ac_cv_search_ddot_=no", "ac_cv_search_dsyevd_=no"])
        if not self.spec.satisfies("+fftw"):
            args.append("ac_cv_header_fftw3_h=no")
        return args

    def setup_run_environment(self, env: EnvironmentModifications) -> None:
        env.set("RASPA_DIR", self.prefix)
        env.set("RASPA2_DIR", self.prefix)

    def test_simulate_help(self):
        """Run simulate -v to verify installation."""
        simulate = which(self.prefix.bin.simulate, required=True)
        out = simulate("-v", output=str, error=str)
        assert "RASPA" in out
