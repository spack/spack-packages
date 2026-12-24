# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack_repo.builtin.build_systems.cuda import CudaPackage

from spack.package import *


class Gaudi(CMakePackage, CudaPackage):
    """An experiment-independent HEP event data processing framework"""

    homepage = "https://gaudi.web.cern.ch/gaudi/"
    git = "https://gitlab.cern.ch/gaudi/Gaudi.git"
    url = "https://gitlab.cern.ch/gaudi/Gaudi/-/archive/v33r1/Gaudi-v33r1.tar.gz"

    tags = ["hep"]

    version("master", branch="master")
    version("41.1", sha256="3bc3f40eec785c4c75f2832c7466595d1505c277d9aad4cb3f768be1882280d5")
    version("41.0", sha256="9d42bdc976927e470ccd712eb0bcd5cfdaa27e82fda896576cbeb023b23ecb7d")
    version("40.6", sha256="674b7f4063f6cb4678e92ffad8e11bd5c25523efc42eb4b66b20c539ed6844dc")
    version("40.5", sha256="3b8cc6f0d677f24eff51d5f51f31880320f4761ab8ebdb57e968397ca53f0e04")
    version("40.4", sha256="dd288f066e09237f2968a2390e80bef5580e0075896116f4d729b9b609bc25c8")
    version("40.3", sha256="134b2f2be08a605e85669fd753c92ac1a982209285c0aa7c23887126f19a0a33")
    version("40.2", sha256="93bf0ae5e33d7d3a5aa36504840ed62aeab9f6f8ddddd4ea1b23bc5455b51e41")
    version("40.1", sha256="f02010c865717d397b8fc8b8bf5d904e711ee2e416f3d12330cf04deaa7a4343")
    version("40.0", sha256="0cfe696967067b23382968a5c5ab1b4b7f38a7dd3ee2e321d1bff0dd8f99d2f9")
    version("39.5", sha256="e19649ce3cde7dafc98033847eca7e0ce9750be04e5a0d35389f2173dc780218")
    version("39.4", sha256="dd698e0788811fa8325ed5f37ecf3fd9bde55720489224a517b52360819564d7")
    version("39.3", sha256="009a306a7413f3207f0d5fa19034186c0bb3c8de0c807d38f515338a41a8a0bc")
    version("39.2", sha256="9697f5092df49187e3d30256c821a4400534e77ddaa2d976ba4bb22745c904d6")
    version("39.1", sha256="acdeddcc2383a127b1ad4b0bdaf9f1c6699b64105e0c1d8095c560c96c157885")
    version("39.0", sha256="faa3653e2e6c769292c0592e3fc35cd98a2820bd6fc0c967cac565808b927262")
    version("38.3", sha256="47e8c65ea446656d2dae54a32205525e08257778cf80f9f029cd244d6650486e")
    version("38.2", sha256="08759b1398336987ad991602e37079f0744e8d8e4e3d5df2d253b8dedf925068")
    version("38.1", sha256="79d42833edcebc2099f91badb6f72708640c05f678cc4521a86e857f112486dc")
    version("38.0", sha256="52f2733fa0af760c079b3438bb9c7e36b28ea704f78b0085458e1918c11e1653")
    version("37.2", sha256="9b866caab46e182de98b59eddbde80d6fa0e670fe4a35906f1518b04bd99b2d2")
    version("37.1", sha256="1d7038fd5dfb5f2517ce57623cf8090549ffe2ea8f0171d534e5c1ca20bd009a")
    version("37.0", sha256="823f3821a4f498ddd2dd123fbb8a3787b361ddfd818f4ab13572076fc9afdfe4")
    version("36.14", sha256="b11e0afcb797d61a305856dfe8079d48d74c6b6867ceccc0a83aab5978c9ba5f")
    version("36.13", sha256="41e711c83428663996c825044b268ce515bef85dad74b4a9453f2207b4b1be7b")
    version("36.12", sha256="dfce9156cedfa0a7234f880a3c395e592a5f3dc79070d5d196fdb94b83ae203e")
    version("36.11", sha256="81664d033b0aa8598a0e4cb7e455e697baeb063a11bbde2390164776238ba9f7")
    version("36.10", sha256="2c1f181c54a76b493b913aeecbd6595236afc08e41d7f1d80be6fe65ac95adb3")
    version("36.9", sha256="b4e080094771f111bd0bcdf744bcab7b028c7e2af7c5dfaa4a977ebbf0160a8f")
    version("36.8", sha256="64b4300a57335af7c1f74c736d7610041a1ef0c1f976e3342a22385b60519afc")
    version("36.7", sha256="8dca43185ba11e1b33f5535d2e384542d84500407b0d1f8cb920be00f05c9716")
    version("36.6", sha256="8fc7be0ce32f99cc6b0be4ebbb246f4bb5008ffbf0c012cb39c0aff813dce6af")
    version("36.5", sha256="593e0316118411a5c5fde5d4d87cbfc3d2bb748a8c72a66f4025498fcbdb0f7e")
    version("36.4", sha256="1a5c27cdc21ec136b47f5805406c92268163393c821107a24dbb47bd88e4b97d")
    version("36.3", sha256="9ac228d8609416afe4dea6445c6b3ccebac6fab1e46121fcc3a056e24a5d6640")
    version("36.2", sha256="a1b4bb597941a7a5b8d60382674f0b4ca5349c540471cd3d4454efbe7b9a09b9")
    version("36.1", sha256="9f718c832313676249e5c3ac76ba4346978ee2328f8cdcb29176498b080402e9")
    version("36.0", sha256="8a0458cef5b616532f9db7cca9fa0e892e602b64c9e93dc0cc6d972e03034830")
    version("35.0", sha256="c01b822f9592a7bf875b9997cbeb3c94dea97cb13d523c12649dbbf5d69b5fa6")

    conflicts("%gcc@:10", when="@39:", msg="Gaudi needs a c++20 capable compiler for this version")
    conflicts("+cuda", when="@:39.1", msg="Gaudi CUDA is only available in version 39.2 and later")

    # Require %gcc@13 for <format> header
    conflicts("%gcc@:12", when="+cuda @39.2:", msg="GaudiCUDA requires gcc-13.1 or later")
    conflicts("%gcc@:12", when="+unwind @39.2:", msg="GaudiProfiling requires gcc-13.1 or later")

    maintainers("drbenmorgan", "vvolkl", "jmcarcell")

    _cxxstd_values = (
        conditional("14", when="@:38"),
        conditional("17", when="@:38"),
        conditional("20", when="@38:41.0"),
        conditional("23", when="@40:"),
    )
    _cxxstd_common = {
        "values": _cxxstd_values,
        "multi": False,
        "description": "Use the specified C++ standard when building.",
    }
    variant("cxxstd", default="17", when="@:38", **_cxxstd_common)
    variant("cxxstd", default="20", when="@39:40", **_cxxstd_common)
    variant("cxxstd", default="23", when="@41:", **_cxxstd_common)

    variant("aida", default=False, description="Build AIDA interfaces support")
    variant("cppunit", default=False, description="Build with CppUnit unit testing", when="@:40.0")
    variant("docs", default=False, description="Build documentation with Doxygen")
    variant("examples", default=False, description="Build examples")
    variant("gaudialg", default=False, description="Build GaudiAlg support", when="@37.0:38")
    variant(
        "gperftools", default=False, description="Build with Google PerfTools support", when="@:39"
    )
    variant("heppdt", default=False, description="Build with HEP Particle Data Table support")
    variant(
        "jemalloc", default=False, description="Build with jemalloc allocator support", when="@:39"
    )
    variant("unwind", default=False, description="Build with unwind call-chains", when="@:39")
    variant(
        "vtune", default=False, description="Build with Intel VTune profiler support", when="@:39"
    )
    variant("xercesc", default=False, description="Build with Xerces-C XML support")
    variant(
        "zstd", default=False, description="Build with zstd compression support", when="@40.6:"
    )
    patch("fmt_fix.patch", when="@36.6:36.12 ^fmt@10:")
    # fix issues with catch2 3.1 and above
    patch(
        "https://gitlab.cern.ch/gaudi/Gaudi/-/commit/110f2189f386c3a23150ccdfdc47c1858fc7098e.diff",
        sha256="b05f6b7c1efb8c3af291c8d81fd1627e58af7c5f9a78a0098c6e3bfd7ec80c15",
        when="@37.1 ^catch2@3.1:",
    )
    # add missing <list> include for newer compilers
    patch(
        "https://gitlab.cern.ch/gaudi/Gaudi/-/commit/54b727f08a685606420703098131b387d3026637.diff",
        sha256="41aa1587a3e59d49e0fa9659577073c091871c2eca1b8b237c177ab98fbacf3f",
        when="@:38.1",
    )

    # add a few missing includes (c++20?)
    patch("includes.patch", when="@37:38")

    # Remove vestigial ROOT component requirement (redundant with
    # v34r1, conflicts with ROOT >=6.36). See
    # https://gitlab.cern.ch/gaudi/Gaudi/-/commit/89f38fab9052093de98d06a2a6e5fda2c9574007
    patch(
        "https://gitlab.cern.ch/gaudi/Gaudi/-/commit/89f38fab9052093de98d06a2a6e5fda2c9574007.diff",
        sha256="6b377fd10828bf26367c26792a5465351f3f0b5f7f6073dbcae6fa9195d4a414",
        when="@38.1:39",
    )
    # Legacy CompressionSetting removed in ROOT 6.36, but used through Gaudi 39.1.
    # See https://gitlab.cern.ch/gaudi/Gaudi/-/merge_requests/1678
    conflicts("^root@6.36:", when="@:39.1")

    # IAuditor: define static strings in implementation
    # https://gitlab.cern.ch/gaudi/Gaudi/-/merge_requests/1781
    # https://gitlab.cern.ch/gaudi/Gaudi/-/merge_requests/1785
    patch(
        "https://gitlab.cern.ch/gaudi/Gaudi/-/commit/ae53669e3845fce50719643e66dedc2569cbd834.diff",
        sha256="52499558f968ad41cde77c4e57d6ea7409f692c22af025433eaf567a70819b27",
        when="@40.0",
    )
    patch(
        "https://gitlab.cern.ch/gaudi/Gaudi/-/commit/31bcb0a31e1daa5b2d8969b0df0c6fbe55af7fa1.diff",
        sha256="f812fae60f17a5a2e75ccd68f0e8c28a1df9e272b569e086ad756ef4fc75661a",
        when="@40.0",
    )

    # These dependencies are needed for a minimal Gaudi build
    depends_on("cxx", type="build")
    depends_on("aida")
    # The boost components that are required for Gaudi
    boost_libs = "+".join(
        [
            "system",
            "filesystem",
            "regex",
            "thread",
            "python",
            "test",
            "program_options",
            "log",
            "graph",
        ]
    )
    depends_on(f"boost@1.70: +{boost_libs}", when="@35:")
    depends_on(f"boost@1.70: +{boost_libs}+fiber", when="@39:")
    # Until gaudi@40.0, there is a build dependency on boost::system, removed in boost@1.89.
    # Ref: https://gitlab.cern.ch/gaudi/Gaudi/-/merge_requests/1809
    conflicts("^boost@1.89:", when="@:40.0", msg="Boost@1.89: requires Gaudi@40.1:")

    depends_on("clhep")
    depends_on("cmake", type="build")
    depends_on("cmake@3.19:", type="build", when="@39:40.0")
    depends_on("cmake@3.29:", type="build", when="@40.1:")
    depends_on("ms-gsl")
    depends_on("fmt")
    depends_on("fmt@:8", when="@:36.9")
    depends_on("fmt@:10", when="@:38")
    depends_on("fmt@:11", when="@:39")
    with when("@36.15:40.3"):
        # GaudiKernel/tests/src/test_PropertyHolder.cpp
        # https://gitlab.cern.ch/gaudi/Gaudi/-/issues/345
        depends_on("fmt@:10", type="test")
        depends_on("fmt@:10", when="+examples")
    depends_on("intel-tbb@:2020.3", when="@:37.0")
    depends_on("tbb", when="@37.1:")
    depends_on("uuid")
    depends_on("nlohmann-json")
    depends_on("python +dbm", type=("build", "run"))
    depends_on("python@3.12: +dbm", type=("build", "run"), when="@41:")
    depends_on("py-networkx", type=("build", "run"))
    depends_on("py-six", type=("build", "run"))
    depends_on("py-pyyaml", type=("build", "run", "test"))
    depends_on("range-v3", when="@:41.0")
    depends_on("root +python +root7 +ssl +tbb")
    # force root to have the same cxxstd
    for _cxxstd in _cxxstd_values:
        for _v in _cxxstd:
            depends_on(f"root cxxstd={_v.value}", when=f"cxxstd={_v.value}")
    depends_on("zlib-api", when="@:40")
    depends_on("py-pytest-cov", when="@39:")

    # Testing dependencies
    for pv in (["catch2", "@36.8:"], ["py-nose", "@35:37"], ["py-pytest", "@36.2:"]):
        depends_on(pv[0], when=pv[1], type="test")
        with when("@:38.1"):
            # Note: until 38.1 gaudi only builds examples when testing enabled
            depends_on(pv[0], when=pv[1] + " +examples")

    # Adding these dependencies triggers the build of most optional components
    depends_on("cppunit", when="+cppunit")
    depends_on("doxygen +graphviz", when="+docs")
    depends_on("gperftools", when="+gperftools")
    depends_on("heppdt", when="+heppdt")
    depends_on("jemalloc", when="+jemalloc")
    depends_on("libunwind", when="+unwind")
    depends_on("xerces-c", when="+xercesc")
    depends_on("zstd", when="+zstd")
    depends_on("pkgconfig", when="@40.6: +zstd")
    # NOTE: pocl cannot be added as a minimal OpenCL implementation because
    #       ROOT does not like being exposed to LLVM symbols.

    # The Intel VTune dependency is taken aside because it requires a license
    depends_on("intel-oneapi-vtune", when="+vtune")

    def patch(self):
        # ensure an empty pytest.ini is present to prevent finding one
        # accidentally in a higher directory than the stage directory
        touch("pytest.ini")

        # ensure <fmt/format.h> is included instead of <format> for 39.2
        if self.spec.satisfies("@39.2"):
            filter_file("<format>", "<fmt/format.h>", "GaudiSvc/src/THistSvc/THistSvc.cpp")

    def cmake_args(self):
        args = [
            # Note: until 38.1, gaudi only builds examples when testing enabled
            self.define(
                "BUILD_TESTING", self.run_tests or self.spec.satisfies("@:38.1 +examples")
            ),
            self.define_from_variant("GAUDI_BUILD_EXAMPLES", "examples"),
            self.define_from_variant("GAUDI_USE_AIDA", "aida"),
            self.define_from_variant("GAUDI_USE_CPPUNIT", "cppunit"),
            self.define_from_variant("GAUDI_USE_CUDA", "cuda"),
            self.define_from_variant("GAUDI_ENABLE_GAUDIALG", "gaudialg"),
            self.define_from_variant("GAUDI_USE_GPERFTOOLS", "gperftools"),
            self.define_from_variant("GAUDI_USE_HEPPDT", "heppdt"),
            self.define_from_variant("GAUDI_USE_JEMALLOC", "jemalloc"),
            self.define_from_variant("GAUDI_USE_UNWIND", "unwind"),
            self.define_from_variant("GAUDI_USE_XERCESC", "xercesc"),
            self.define_from_variant("GAUDI_USE_DOXYGEN", "docs"),
            self.define_from_variant("GAUDI_USE_ZSTD", "zstd"),
            # needed to build core services like rndmsvc
            self.define("GAUDI_USE_CLHEP", True),
            # todo:
            self.define("GAUDI_USE_INTELAMPLIFIER", False),
        ]
        # Release notes for v39.0: https://gitlab.cern.ch/gaudi/Gaudi/-/releases/v39r0
        # Gaudi@39: needs C++ >= 20, and we need to force CMake to use C++ 20 with old gcc:
        args.append(self.define_from_variant("GAUDI_CXX_STANDARD", "cxxstd"))
        if self.spec.satisfies("%apple-clang"):
            # fixes a build error with apple-clang
            args.append(self.define("CMAKE_CXX_FLAGS", "-fmodules"))

        return args

    def setup_run_environment(self, env: EnvironmentModifications) -> None:
        # environment as in Gaudi.xenv
        env.prepend_path("PATH", self.prefix.scripts)
        env.prepend_path("PYTHONPATH", self.prefix.python)

        # Note: ROOT dependency automatically sets up ROOT environment vars

        # ...but Gaudi additionally requires a path variable about itself
        for lib_path in [self.prefix.lib, self.prefix.lib64]:
            env.prepend_path("LD_LIBRARY_PATH", lib_path)
            # GAUDI_PLUGIN_PATH currently only used on macos
            # but may replace LD_LIBRARY_PATH in the future
            env.prepend_path("GAUDI_PLUGIN_PATH", lib_path)

    def url_for_version(self, version):
        if version.isdevelop():
            return f"https://gitlab.cern.ch/gaudi/Gaudi/-/archive/{version}/Gaudi-{version}.tar.gz"

        major = str(version[0])
        minor = str(version[1])
        url = "https://gitlab.cern.ch/gaudi/Gaudi/-/archive/v{0}r{1}/Gaudi-v{0}r{1}.tar.gz".format(
            major, minor
        )
        return url
