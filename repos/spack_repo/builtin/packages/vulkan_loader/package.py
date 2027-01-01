# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class VulkanLoader(CMakePackage):
    """Vulkan loader for discovering and dispatching to installed drivers."""

    homepage = "https://github.com/KhronosGroup/Vulkan-Loader"
    url = "https://github.com/KhronosGroup/Vulkan-Loader/archive/refs/tags/vulkan-sdk-1.4.370.0.tar.gz"

    license("Apache-2.0")

    version("1.4.370.0", sha256="9cee8f35624609197e5d9893867bd49b6be2c527099925bf782c916883abaff3")

    depends_on("cmake@3.22.1:", type="build")
    depends_on("c", type="build")
    depends_on("pkgconfig", type="build")
    depends_on("vulkan-headers@=1.4.370.0", when="@=1.4.370.0")

    for wsi_platform in ("linux", "freebsd"):
        with when(f"platform={wsi_platform}"):
            depends_on("libx11")
            depends_on("libxcb")
            depends_on("libxrandr")

    def cmake_args(self):
        return [self.define("CMAKE_INSTALL_LIBDIR", "lib")]

    @run_after("install")
    def set_pkgconfig_header_path(self):
        # Upstream shares the loader and header prefixes when writing vulkan.pc.
        pc_file = self.prefix.lib.pkgconfig.join("vulkan.pc")
        filter_file(
            "^includedir=.*", f"includedir={self.spec['vulkan-headers'].prefix.include}", pc_file
        )
