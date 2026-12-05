# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Scinumtools3(CMakePackage):
    """SciNumTools3 provides unit-aware numerical types and validated
    scientific parameters through C++, C, Python, and command-line interfaces.
    """

    homepage = "https://github.com/scinumtools/snt3"
    url = "https://github.com/scinumtools/snt3/archive/refs/tags/v0.12.0.tar.gz"

    maintainers("vrtulka23")

    license("MIT", checked_by="vrtulka23")

    version("0.12.0", sha256="cf1437019cf716defbdfb775c631a829a3046f7edbe94e1d465603174f519e43")

    variant("capi", default=True, description="Build the C API")
    variant("cli", default=True, description="Build the snt command-line interface")

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("cmake@3.24:", type="build")
    depends_on("hdf5~mpi~hl", type=("build", "link"))
    depends_on("curl", type=("build", "link"), when="+cli")
    depends_on("python@3.9:", type=("build", "run"), when="+cli")

    def cmake_args(self):
        return [
            self.define("ENABLE_UNIT_TESTS", False),
            self.define("RUN_UNIT_TESTS", False),
            self.define("ENABLE_CORE", True),
            self.define("ENABLE_EXS", True),
            self.define("ENABLE_VAL", True),
            self.define("ENABLE_PUQ", True),
            self.define("ENABLE_DIP", True),
            self.define("ENABLE_MAT", True),
            self.define("ENABLE_API", True),
            self.define("ENABLE_BINDING_PYTHON", False),
            self.define_from_variant("ENABLE_BINDING_C", "capi"),
            self.define("ENABLE_SNT_REPORT", False),
            self.define("ENABLE_SNT_SERVER", False),
            self.define("ENABLE_SNT_MCP", False),
            self.define("ENABLE_SNT_VIEW", False),
            self.define("ENABLE_SNT_DMAP", False),
            self.define_from_variant("ENABLE_EXEC_APPS", "cli"),
            self.define_from_variant("ENABLE_EXEC_APPS_SNT", "cli"),
            self.define("ENABLE_EXEC_EXAMPLES", False),
            self.define("ENABLE_EXEC_BENCHMARKS", False),
        ]

    @when("+cli")
    def test_cli(self):
        """Check that the snt executable reports the package version."""
        snt = Executable(self.prefix.bin.snt)
        assert snt("--version", output=str).strip() == self.spec.version.string
