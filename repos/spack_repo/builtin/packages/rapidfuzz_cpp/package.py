# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class RapidfuzzCpp(CMakePackage):
    """Header-only C++ library for fuzzy string matching and string metrics."""

    homepage = "https://github.com/rapidfuzz/rapidfuzz-cpp"
    url = "https://github.com/rapidfuzz/rapidfuzz-cpp/archive/refs/tags/v4.1.0.tar.gz"

    maintainers("robertexternbrink")

    license("MIT")

    version("4.1.0", sha256="7bee32eb3bc342c5ecedd877eb853cc46aa0d3dff1e1bb62571da61f70f3eaeb")
    version("3.4.0", sha256="3a5883dfc160f8e28f9e9e8e9a43a279c13bf9ff9f40aaeb22d595e4f596c3a1")

    depends_on("cxx", type="build")
    depends_on("cmake@3.5:", type="build")
