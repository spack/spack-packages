# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.waf import WafPackage

from spack.package import *


class Meric(WafPackage):
    """MERIC runtime system for parallel applications energy consumption measurement,
    dynamic behavior detection, and dynamic power-management knobs tuning
    according to the READEX approach."""

    homepage = "https://github.com/It4innovations/MERIC"

    license("BSD-3-Clause")

    version(
        "3.2.0",
        sha256="9bd7bf67ee8ce78fb2c0a962b77684862b18d33bc91fb095c3b0bf3005a9538b",
        url="https://zenodo.org/records/25278941/files/meric-3.2.0.tar.gz",
    )

    variant("nvml", default=False, description="Enable NVML support")

    depends_on("cxx", type="build")
    depends_on("fortran", type="build")

    depends_on("gmake", type="test")

    depends_on("mpi")
    depends_on("cuda", when="+nvml")

    def configure_args(self):
        args = []
        if self.spec.satisfies("+nvml"):
            cuda_lib_dir = self.spec["cuda"].libs.directories[0]
            cuda_stubs_dir = join_path(cuda_lib_dir, "stubs")
            args.append(f"--libpaths={cuda_stubs_dir}")
        return args

    sanity_check_is_dir = ["bin", "include", "lib"]
    sanity_check_is_file = [
        "bin/systemInfo",
        "bin/mericStatic",
        "bin/wrapper",
        "include/meric.h",
        "include/meric_ext.h",
        "include/timeprof.h",
        "include/meric_fortran_interface.h90",
        "include/meric_mod.F90",
        "lib/libmeric_ext.a",
        "lib/libmeric.a",
        "lib/libmeric.so",
        "lib/libmericmpi.a",
        "lib/libmericmpi.so",
        "lib/libtimeprof.a",
        "lib/libtimeprof.so",
        "lib/libtimeprofmpi.a",
        "lib/libtimeprofmpi.so",
    ]

    def install_test(self):
        bin_dir = self.prefix.bin
        test_dir = join_path(self.stage.source_path, "test")

        test_power_monitoring = Executable(join_path(test_dir, "test-power-monitoring.sh"))
        test_power_monitoring.add_default_env("MERIC_SANITY_PATH_TO_BINARIES", bin_dir)
        test_power_monitoring.add_default_env("MERIC_SANITY_PATH_TO_TESTS", test_dir)
        test_power_monitoring()
