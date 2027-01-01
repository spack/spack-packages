# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

import os

from spack_repo.builtin.build_systems.cmake import CMakePackage
from spack_repo.builtin.build_systems.rocm import ROCmLibrary, ROCmPackage

from spack.package import *


class RocmValidationSuite(ROCmLibrary, CMakePackage):
    """The ROCm Validation Suite (RVS) is a system administrators
    and cluster manager's tool for detecting and troubleshooting
    common problems affecting AMD GPU(s) running in a high-performance
    computing environment, enabled using the ROCm software stack on a
    compatible platform."""

    homepage = "https://github.com/ROCm/ROCmValidationSuite"
    git = "https://github.com/ROCm/ROCmValidationSuite.git"
    url = "https://github.com/ROCm/ROCmValidationSuite/archive/rocm-6.4.3.tar.gz"
    tags = ["rocm"]

    version(
        "10.3.0",
        branch="release/rvs-1.7.x",
        commit="a968ca6402e0d2d9e2a162fa6b50bf1429e249d1",
        submodules=True,
    )
    version(
        "10.2.0",
        tag="v1.8.0",
        commit="450cdcf22f0905191ef5448fc6a7a57c9fdbeda6",
        submodules=True,
    )
    # Version 10.1.0 uses v1.7.0 tag. TransferBench is a submodule at
    # external/TransferBench; a GitHub tarball does not include it.
    version(
        "10.1.0",
        tag="v1.7.0",
        commit="cf0eff2d47c7bfc49553e2ae922d0f6d0f24bf44",
        submodules=True,
    )
    # Version 10.0.0 uses v1.6.0 tag
    version(
        "10.0.0",
        url="https://github.com/ROCm/ROCmValidationSuite/archive/refs/tags/v1.6.0.tar.gz",
        sha256="1cce2345dafbe1d1ae929c11f4371cfb4fe23b6b9063976d5da05c55cdeb539c",
    )
    # Version 7.14.0 uses v1.5.0 tag
    version(
        "7.14.0",
        url="https://github.com/ROCm/ROCmValidationSuite/archive/refs/tags/v1.5.0.tar.gz",
        sha256="4182f854d14777752793220f051dd1070929c845b233fe3e019c9d2d5792bd41",
    )
    # Version 7.13.0 uses release/rvs-1.4.x branch
    version(
        "7.13.0",
        url="https://github.com/ROCm/ROCmValidationSuite/archive/refs/heads/release/rvs-1.4.x.tar.gz",
        sha256="d774c1021751e29da33ec73883ac32553693e22cf6ab93aa335aa30f00c13b32",
    )

    license("MIT")

    maintainers("srekolam", "renjithravindrankannath", "afzpatel")
    executables = ["rvs"]

    rocm_url_map = [(None, "https://github.com/ROCm/ROCmValidationSuite/archive/rocm-{0}.tar.gz")]

    version("7.2.3", sha256="363009b394350a2ae1d8debe7092c96ab5aa2b183487aed6834580979e969c8c")
    version("7.2.1", sha256="737c30e9ded3b9b70b85973aca49cf98015eff890eb8bb81c940f04f1079b7c9")
    version("7.2.0", sha256="d4c7252104431542fb748afd2e17eb9d86ad87f490b19a3fa343721222d67910")
    version("7.1.1", sha256="eecce5e1597f2da152feffe6ac6aec9234a686f10591c58995e1120d601f3128")
    version("7.1.0", sha256="ef2ef3a6468e9dc47061afa91d862870c08cbdb7a6c883880d11eb168427bba9")
    version("7.0.2", sha256="c4f2e8732e9f8fcabc925f97a5617fc89f6ae4d872987c34d407ac60c9883efc")
    version("7.0.0", sha256="093951bfe198a47871137329341ca3d0fdb175183fc1121eb80cbac9da542317")
    version("6.4.3", sha256="2ed24ee2a4bd581515fbdea1c182f377b84be15d8a75ad448bafdc3380fe3624")
    version("6.4.2", sha256="2db0210ae6c894a8480bad0f50ea7553a5b2b14f6969006af666b9d1779285f7")
    version("6.4.1", sha256="2a0ce3e037e2eaee5a29bb796813f94faa9e080af29937583e5ddba7af3c3acb")
    version("6.4.0", sha256="1963aa0ec6f6b7e957a5521dbfba615c2047ef7f432048b4a14c979c90a6f995")
    version("6.3.3", sha256="3d1afc47f6bd491991f6deb80f84d00041497e7fd564fd0129622263b5b87cc1")
    version("6.3.2", sha256="c13d1efc21358901074f73c48f9cc8531cd5c6d28b7702d022f3efbbaf4b4286")
    version("6.3.1", sha256="5a5ec682729292d57838191e217a3475d662c5c25a7bd79c4996fdf4b5e36a5a")
    version("6.3.0", sha256="1e2b7eee002dd922625bcf792104e265cc5a57bec21f13d79d68036aa84b422f")
    version("6.2.4", sha256="ccdea6e955ca145a29d47da74d77b14196c935b57502edaed37fd18029b5220c")
    version("6.2.1", sha256="7e1f4f391a5b31087585b250136f3a8c1fdf4c609880499575291c61b3ebbc15")
    version("6.2.0", sha256="03913a1aae426b9fbb7a4870f408a3af1b8b7d32766515eaccb43107673fe631")
    version("6.1.2", sha256="8ff0c4ec538841d6b8d008d3849a99173cc5a02df5cf4a11dc1d52f630e079c5")
    version("6.1.1", sha256="72d1a40bce5b68f7d5959e10c07576234640b9c9fcb24d6301a76336629d9962")
    version("6.1.0", sha256="712f49bfe3a62c9f9cc6f9dc1c593b57e0b45158bb270d685d1141c9a9e90387")
    version("6.0.2", sha256="8286d00ce290eeace3697138da9d7a9669f54152e5febcd9e5c5156ae79f0c0c")
    version("6.0.0", sha256="a84e36b5e50e70ba033fb6bc6fa99da2e32bf7eaef2098df3164365a77a8f14c")
    version("5.7.1", sha256="202f2b6e014bbbeec40af5d3ec630c042f09a61087a77bd70715d81044ea4d65")
    version("5.7.0", sha256="f049b7786a220e9b6dfe099f17727dd0d9e41be9e680fe8309eae400cc5536ea")

    # default to an 'auto' variant until amdgpu_targets can be given a better default than 'none'
    amdgpu_targets = ROCmPackage.amdgpu_targets
    variant(
        "amdgpu_target",
        description="AMD GPU architecture",
        values=disjoint_sets(("auto",), amdgpu_targets)
        .with_default("auto")
        .with_error(
            "the values 'auto' and 'none' are mutually exclusive with any of the other values"
        )
        .with_non_feature_values("auto", "none"),
        sticky=True,
    )

    depends_on("c", type="build")
    depends_on("cxx", type="build")  # generated
    patch("008-correcting-library-and-include-path-WITHOUT-RVS-BUILD-TESTS.patch", when="@5.7")

    # Replacing ROCM_PATH with corresponding package prefix path.
    # Adding missing package package prefix paths.
    # It expects rocm components headers and libraries in /opt/rocm
    # It doesn't find package to include the library and include path without this patch.
    patch("009-replacing-rocm-path-with-package-path.patch", when="@6.0")
    patch("009-replacing-rocm-path-with-package-path-6.1.patch", when="@6.1:6.2.0")
    patch("009-replacing-rocm-path-with-package-path-6.2.1.patch", when="@6.2.1:6.2.4")
    patch(
        "https://github.com/ROCm/ROCmValidationSuite/commit/bd63256d43d11ae09a2c203e05cb002c7a730c59.patch?full_index=1",
        sha256="bd63baeb4dea00ac4104ef7e9fab907bc04a1eccb93036478c005d0ac11034de",
        when="@6.3",
    )
    patch("010-add-drm-include-path.patch", when="@6.4")
    # https://github.com/ROCm/ROCmValidationSuite/pull/998
    patch("011_add_inc_and_lib_path_for_pciutils.patch", when="@7.0:7.2")
    patch("011_add_inc_and_lib_path_for_pciutils-7.13.patch", when="@7.13:7.14")
    patch("011_add_inc_and_lib_path_for_pciutils-10.0.patch", when="@10.0")
    patch("011_add_inc_and_lib_path_for_pciutils-10.1.patch", when="@10.1")
    patch("011_add_inc_and_lib_path_for_pciutils-10.2.patch", when="@10.2")
    patch("011_add_inc_and_lib_path_for_pciutils-10.3.patch", when="@10.3")
    patch("012-hipblaslt-libdir-lib64.patch", when="@7.0:")
    patch("013-add-hiprand-includes-7.13.patch", when="@7.13:10.0")
    patch("013-add-hiprand-includes-10.1.patch", when="@10.1:")
    patch("014-skip-external-downloads-10.0.patch", when="@10.0")
    patch(
        "https://github.com/ROCm/ROCmValidationSuite/commit/fcbc022fdc9785e42325557fac3f5ab995a36c12.patch?full_index=1",
        sha256="bda8587f1fe0effc24e918bd2a21287020974a935b8caac7e08e22af39269ada",
        when="@10.1",
    )
    depends_on("cmake@3.5:", type="build")
    depends_on("zlib-api", type="link")
    depends_on("yaml-cpp~shared")
    depends_on("googletest")
    depends_on("doxygen", type="build")
    depends_on("libdrm", when="@6.4:")
    depends_on("pciutils+shared", when="@6.4:")
    depends_on("numactl", when="@7.13:")

    # needed for air-gapped environments
    resource(
        name="mxDataGenerator",
        url="https://github.com/ROCm/mxDataGenerator/archive/12c016dc694139317feb2e23c59028fde70beaf4.tar.gz",
        sha256="a0c0a78684da2d26ee883ccc632c8f51a4b00cfd3915707f9675cc8c0cf96483",
        destination="deps",
        placement="mxDataGenerator",
        when="@10.0:",
    )
    resource(
        name="TransferBench",
        url="https://github.com/ROCm/TransferBench/archive/c78c4aec95e5e8317ddecdf6e224443f63473312.tar.gz",
        sha256="714945ef60b5d386f938746c872a8d8f48dbc9036a2e1974c0ac04fc8d468d83",
        destination="deps",
        placement="TransferBench",
        when="@10.0",
    )
    # RVS builds a static libpci.a from pciutils v3.7.0. The shared pciutils
    # dependency is not a substitute: the pci_dev layout changed after 3.7.0.
    resource(
        name="pciutils",
        url="https://github.com/pciutils/pciutils/archive/v3.7.0.tar.gz",
        sha256="ea768aa0187ba349391c6c157445ecc2b42e7d671fc1ce8c53ff5ef513f1e2ab",
        destination="deps",
        placement="pciutils",
        when="@10.1:",
    )

    def setup_build_environment(self, env: EnvironmentModifications) -> None:
        spec = self.spec
        env.set("HIPCC_PATH", spec["hip"].prefix)

    for ver in [
        "5.7.0",
        "5.7.1",
        "6.0.0",
        "6.0.2",
        "6.1.0",
        "6.1.1",
        "6.1.2",
        "6.2.0",
        "6.2.1",
        "6.2.4",
    ]:
        depends_on(f"hsakmt-roct@{ver}", when=f"@{ver}")

    for ver in [
        "5.7.0",
        "5.7.1",
        "6.0.0",
        "6.0.2",
        "6.1.0",
        "6.1.1",
        "6.1.2",
        "6.2.0",
        "6.2.1",
        "6.2.4",
        "6.3.0",
        "6.3.1",
        "6.3.2",
        "6.3.3",
        "6.4.0",
        "6.4.1",
        "6.4.2",
        "6.4.3",
    ]:
        depends_on(f"rocm-smi-lib@{ver}", when=f"@{ver}")

    for ver in [
        "5.7.0",
        "5.7.1",
        "6.0.0",
        "6.0.2",
        "6.1.0",
        "6.1.1",
        "6.1.2",
        "6.2.0",
        "6.2.1",
        "6.2.4",
        "6.3.0",
        "6.3.1",
        "6.3.2",
        "6.3.3",
        "6.4.0",
        "6.4.1",
        "6.4.2",
        "6.4.3",
        "7.0.0",
        "7.0.2",
        "7.1.0",
        "7.1.1",
        "7.2.0",
        "7.2.1",
        "7.2.3",
        "7.13.0",
        "7.14.0",
        "10.0.0",
        "10.1.0",
        "10.2.0",
        "10.3.0",
    ]:
        depends_on(f"hip@{ver}", when=f"@{ver}")
        depends_on(f"rocminfo@{ver}", when=f"@{ver}")
        depends_on(f"rocblas@{ver}", when=f"@{ver}")
        depends_on(f"hsa-rocr-dev@{ver}", when=f"@{ver}")

    for ver in [
        "6.2.1",
        "6.2.4",
        "6.3.0",
        "6.3.1",
        "6.3.2",
        "6.3.3",
        "6.4.0",
        "6.4.1",
        "6.4.2",
        "6.4.3",
        "7.0.0",
        "7.0.2",
        "7.1.0",
        "7.1.1",
        "7.2.0",
        "7.2.1",
        "7.2.3",
        "7.13.0",
        "7.14.0",
        "10.0.0",
        "10.1.0",
        "10.2.0",
        "10.3.0",
    ]:
        depends_on(f"hiprand@{ver}", when=f"@{ver}")
        depends_on(f"rocrand@{ver}", when=f"@{ver}")

    for ver in [
        "6.3.0",
        "6.3.1",
        "6.3.2",
        "6.3.3",
        "6.4.0",
        "6.4.1",
        "6.4.2",
        "6.4.3",
        "7.0.0",
        "7.0.2",
        "7.1.0",
        "7.1.1",
        "7.2.0",
        "7.2.1",
        "7.2.3",
        "7.13.0",
        "7.14.0",
        "10.0.0",
        "10.1.0",
        "10.2.0",
        "10.3.0",
    ]:
        depends_on(f"hipblaslt@{ver}", when=f"@{ver}")

    for ver in ["7.0.0", "7.0.2", "7.1.0", "7.1.1"]:
        depends_on(f"rocm-openmp-extras@{ver}", when=f"@{ver}")

    for ver in [
        "7.0.0",
        "7.0.2",
        "7.1.0",
        "7.1.1",
        "7.2.0",
        "7.2.1",
        "7.2.3",
        "7.13.0",
        "7.14.0",
        "10.0.0",
        "10.1.0",
        "10.2.0",
        "10.3.0",
    ]:
        depends_on(f"amdsmi@{ver}", when=f"@{ver}")

    for tgt in ROCmPackage.amdgpu_targets:
        depends_on(f"hipblaslt amdgpu_target={tgt}", when=f"amdgpu_target={tgt}")
        depends_on(f"rocrand amdgpu_target={tgt}", when=f"amdgpu_target={tgt}")
        depends_on(f"hiprand amdgpu_target={tgt}", when=f"amdgpu_target={tgt}")
        depends_on(f"rocblas amdgpu_target={tgt}", when=f"amdgpu_target={tgt}")

    def patch(self):
        if self.spec.satisfies("@:5.7"):
            filter_file(
                r"@ROCM_PATH@/rvs", self.spec.prefix.rvs, "rvs/conf/deviceid.sh.in", string=True
            )
        elif self.spec.satisfies("@6.0:6.1"):
            filter_file(
                "@ROCM_PATH@/rvs", self.spec.prefix.bin, "rvs/conf/deviceid.sh.in", string=True
            )

    def cmake_args(self):
        args = [
            self.define("RVS_BUILD_TESTS", False),
            self.define("UT_INC", self.spec["googletest"].prefix.include),
        ]

        if self.spec.satisfies("@6.2.1:6.2.4") or self.spec.satisfies("@7.13:"):
            args.append(self.define("HIPRAND_DIR", self.spec["hiprand"].prefix))
            args.append(self.define("ROCRAND_DIR", self.spec["rocrand"].prefix))

        libloc = self.spec["googletest"].prefix.lib64
        if not os.path.isdir(libloc):
            libloc = self.spec["googletest"].prefix.lib
        args.append(self.define("UT_LIB", libloc))
        if self.spec.satisfies("@:6.2"):
            args.append(self.define("HIP_PATH", self.spec["hip"].prefix))
            args.append(self.define("HSA_PATH", self.spec["hsa-rocr-dev"].prefix))
            args.append(self.define("ROCM_SMI_DIR", self.spec["rocm-smi-lib"].prefix))
            args.append(self.define("ROCBLAS_DIR", self.spec["rocblas"].prefix))
            args.append(self.define("YAML_CPP_INCLUDE_DIRS", self.spec["yaml-cpp"].prefix.include))

            libloc = self.spec["hsakmt-roct"].prefix.lib64
            if not os.path.isdir(libloc):
                libloc = self.spec["hsakmt-roct"].prefix.lib
            args.append(self.define("HSAKMT_LIB_DIR", libloc))

        if self.spec.satisfies("@6.3.0:"):
            args.append(self.define("CMAKE_INSTALL_RPATH", self.spec.prefix.lib))
            args.append(self.define("CPACK_PACKAGING_INSTALL_PREFIX", self.spec.prefix))

        if self.spec.satisfies("@7.1:"):
            # hipblaslt config file no longer sets this
            args.append(
                self.define("hipblaslt_INCLUDE_DIR", self.spec["hipblaslt"].prefix.include)
            )

        if self.spec.satisfies("@10.0:"):
            args.append(
                self.define(
                    "MXDATAGENERATOR_INC_DIR",
                    join_path(self.stage.source_path, "deps", "mxDataGenerator", "lib", "include"),
                )
            )
        if self.spec.satisfies("@10.0"):
            args.append(
                self.define(
                    "TRANSFERBENCH_INC_DIR",
                    join_path(self.stage.source_path, "deps", "TransferBench", "src", "header"),
                )
            )
        if self.spec.satisfies("@10.1:"):
            args.append(
                self.define(
                    "PCIUTILS_SRC_DIR",
                    join_path(self.stage.source_path, "deps", "pciutils"),
                )
            )

        return args
