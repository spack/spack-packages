# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Kaminpar(CMakePackage):
    """KaMinPar is a shared-memory parallel graph partitioner, and dKaMinPar its
    distributed-memory counterpart, for partitioning large graphs into k balanced
    blocks with small edge cut."""

    homepage = "https://github.com/KaHIP/KaMinPar"
    url = "https://github.com/KaHIP/KaMinPar/archive/refs/tags/v3.7.4.tar.gz"
    git = "https://github.com/KaHIP/KaMinPar.git"

    maintainers("MatthewBonanni")

    license("MIT", checked_by="MatthewBonanni")

    version("3.7.4", sha256="b664f71880a0ab4cd9f466fef9bd55250d2e22fb3976ce3145bd85623d3ecff7")
    version("3.7.3", sha256="52f131d96dddc121f9015070bf044de20349fb0b18ebbb92e67af38b49032d8c")

    variant("distributed", default=False, description="Build dKaMinPar, the MPI partitioner")
    variant("64bit_node_ids", default=False, description="Use 64-bit node IDs")
    variant("64bit_edge_ids", default=False, description="Use 64-bit edge IDs")
    variant("io", default=False, description="Build the graph IO libraries")
    variant("apps", default=False, description="Build the command line partitioners")
    variant(
        "sparsehash", default=True, when="@:3.7.3", description="Use Google Sparsehash hash tables"
    )
    variant("pic", default=True, description="Build position-independent code")

    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("cmake@3.21:", type="build")

    depends_on("tbb")
    depends_on("mpi", when="+distributed")
    depends_on("kagen", when="+distributed+io")
    depends_on("kagen", when="+distributed+apps")
    depends_on("sparsehash", when="+sparsehash")
    depends_on("numactl", when="platform=linux")
    depends_on("googletest", type="test")

    # The installed KaMinParConfig.cmake looks up KaGen, under the wrong case, whenever it was
    # built with +distributed, although only the IO library links KaGen
    patch("kagen-dependency.patch", when="+distributed")

    def cmake_args(self):
        args = [
            self.define_from_variant("KAMINPAR_BUILD_DISTRIBUTED", "distributed"),
            self.define_from_variant("KAMINPAR_64BIT_NODE_IDS", "64bit_node_ids"),
            self.define_from_variant("KAMINPAR_64BIT_EDGE_IDS", "64bit_edge_ids"),
            self.define_from_variant("KAMINPAR_BUILD_IO", "io"),
            self.define_from_variant("KAMINPAR_BUILD_APPS", "apps"),
            self.define_from_variant("CMAKE_POSITION_INDEPENDENT_CODE", "pic"),
            self.define("BUILD_TESTING", self.run_tests),
            # kassert, the optional assertion library, is not packaged
            self.define("KAMINPAR_BUILD_WITH_KASSERT", False),
            self.define("KAMINPAR_BUILD_WITH_CCACHE", False),
            self.define("KAMINPAR_BUILD_WITH_MTUNE_NATIVE", False),
            # Every dependency comes from Spack: never fall back to downloading one
            self.define("FETCHCONTENT_FULLY_DISCONNECTED", True),
        ]
        if self.spec.satisfies("@:3.7.3"):
            args.append(self.define_from_variant("KAMINPAR_BUILD_WITH_SPARSEHASH", "sparsehash"))
        if self.spec.satisfies("platform=linux"):
            numa = find_libraries("libnuma", self.spec["numactl"].prefix, recursive=True)
            args.append(self.define("NUMA_LIB", numa[0]))
        return args
