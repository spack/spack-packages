# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack_repo.builtin.build_systems.rocm import ROCmLibrary

from spack.package import *


class Libhipcxx(ROCmLibrary, CMakePackage):
    """libhipcxx is the HIP port of NVIDIA's libcu++: a header-only C++
    standard library for heterogeneous (GPU/CPU) HIP code."""

    homepage = "https://github.com/ROCm/libhipcxx"
    git = "https://github.com/ROCm/libhipcxx.git"
    tags = ["rocm"]

    maintainers("srekolam", "renjithravindrankannath", "afzpatel")

    license("Apache-2.0")

    rocm_url_map = [
        (None, "https://github.com/ROCm/libhipcxx/archive/refs/tags/therock-{1}.{2}.tar.gz"),
    ]
    version("10.3.0", branch="docs/10.3.0", commit="3bf46261f98345edb028c5d715a148cea822371b")
    version("10.2.0", branch="docs/10.2.0", commit="7efdda632f29b72b97f53c40096849c2ef77b1e1")

    depends_on("cxx", type="build")  # generated

    depends_on("cmake@3.21:", type="build")

    for ver in ["10.2.0", "10.3.0"]:
        depends_on(f"rocm-cmake@{ver}:", type="build", when=f"@{ver}")

    def cmake_args(self):
        return [
            # Headers are installed unconditionally by libhipcxxInstallRules.cmake;
            # these only gate enable_language(HIP)/(CUDA) and the test/benchmark
            # subdirectories, none of which this header-only package needs.
            self.define("LIBCUDACXX_ENABLE_HIP", False),
            self.define("LIBCUDACXX_ENABLE_CUDA", False),
            self.define("libhipcxx_ENABLE_CMAKE_TESTS", False),
            self.define("LIBCUDACXX_ENABLE_LIBCUDACXX_TESTS", False),
        ]
