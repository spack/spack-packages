# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack_repo.builtin.build_systems.rocm import ROCmLibrary

from spack.package import *


class RocprofTraceDecoder(ROCmLibrary, CMakePackage):
    """ROCm trace decoder library for rocprofiler-sdk"""

    homepage = "https://github.com/ROCm/rocm-systems"
    git = "https://github.com/ROCm/rocm-systems.git"

    rocm_url_map = [
        (None, "https://github.com/ROCm/rocm-systems/archive/refs/tags/therock-{1}.{2}.tar.gz"),
    ]
    tags = ["rocm"]

    maintainers("afzpatel", "srekolam", "renjithravindrankannath")

    license("MIT")

    version(
        "10.3.0", branch="release/therock-10.3", commit="21fbb5662e3409fb6649c60e08e05f46f9e424a5"
    )
    version("10.2.0", sha256="8559e088a7ac9f9c28399c714f6c18afc5fdd443f1da0ba209c6aa195196afb1")
    version(
        "10.1.0",
        sha256="31dc4296cb15c3eada729743731d236ee4a52e4a2a301b9da9075b94c012be19",
    )
    version(
        "10.0.0",
        sha256="f30517ed6d9e18cde104eb487f173e62fed0175083a9498ca383f8136a9f4eec",
    )

    depends_on("c", type="build")
    depends_on("cxx", type="build")

    depends_on("cmake@3.16:", type="build")
    # rocprof-trace-decoder dependency for newer versions
    for ver in ["10.0.0", "10.1.0", "10.2.0", "10.3.0"]:
        depends_on(f"rocm-cmake@{ver}", when=f"@{ver}")

    @property
    def root_cmakelists_dir(self):
        return "projects/rocprof-trace-decoder"

    def cmake_args(self):
        args = []
        return args
