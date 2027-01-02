# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

import glob
import os

from spack_repo.builtin.build_systems.cuda import CudaPackage
from spack_repo.builtin.build_systems.python import PythonPackage, PythonPipBuilder
from spack_repo.builtin.build_systems.rocm import ROCmPackage

from spack.package import *

rocm_dependencies = [
    "comgr",
    "hip",
    "hipblas",
    "hipblaslt",
    "hipcub",
    "hipfft",
    "hiprand",
    "hipsolver",
    "hipsparse",
    "hsa-rocr-dev",
    "miopen-hip",
    "rccl",
    "rocblas",
    "rocfft",
    "rocminfo",
    "rocprim",
    "rocrand",
    "rocsolver",
    "rocsparse",
    "roctracer-dev",
    "rocm-core",
]


class PyJaxlib(PythonPackage, CudaPackage, ROCmPackage):
    """XLA library for Jax.

    jaxlib is the support library for JAX. While JAX itself is a pure Python package,
    jaxlib contains the binary (C/C++) parts of the library, including Python bindings,
    the XLA compiler, the PJRT runtime, and a handful of handwritten kernels.
    """

    homepage = "https://github.com/jax-ml/jax"
    url = "https://github.com/jax-ml/jax/archive/refs/tags/jax-v0.4.34.tar.gz"

    license("Apache-2.0")
    maintainers("adamjstewart", "jonas-eschle", "afzpatel")

    # The GPU plugins import jax, which depends on jaxlib
    skip_modules = ["jax_plugins"]

    version("0.12.2", sha256="e30e71b2598936c1fa0d2f435bc83105a0fbc2baa6da93d7036e7c78309336c4")
    version("0.12.1", sha256="be61de89ec651bd896544cab1bfb458286625c1749a73b0d143971eb5291d96a")
    version("0.12.0", sha256="341203199c5f331beefb73ecb3a8eec239b44e58aca63c5fdf85b0c97a638b1d")
    version("0.11.2", sha256="12dd77d86ec5a316be6038c9a597a1479bce13c828722a249b022e774b2eff75")
    version("0.11.1", sha256="ef9826243bcb8eae6d39ac71580bb39154fbeca51b40c2371aab5db1a797dfb4")
    version("0.11.0", sha256="007ef373573ff2fb8a5485679b791581fda328754fd7ae491de3bcdb0fc70d07")
    version("0.10.2", sha256="fa7214ab31ed1cd418b4305807e9c4f3f175c783eeea40c28e0f77c3f4c24bc7")
    version("0.10.1", sha256="15983d01b0c858738b16b19b773459d22449992ce1ee97688cc532ea0047de9e")
    version("0.10.0", sha256="12ae17617d1346e2f98cfc48c1a000adc7389784eb119e8108a22dfd57cbb8c3")
    version("0.9.2", sha256="9e67faaa74be4539e397fe61317568545f9ea325ddf1f7f534929d508786f29e")
    version("0.9.1", sha256="1bdae0c3311165437461e9afe05b76de2adb9ce86b557b4bd270b0ec411ff27d")
    version("0.9.0", sha256="8525c72ac7ea01851297df5b25ca4622c65299c265c87dfe78420bb29e7b1bb3")
    version("0.8.3", sha256="fad6506b91b761842263dc6a9691ecc4f584b313a214ed6c89b6e5d899a69a3d")
    version("0.8.2", sha256="f7e5080c97c1aaffb490a17d174cb59a83dd037800d9c41d309287bebd15b0b8")
    version("0.8.1", sha256="38882602112dadfd49a2c74868a0722574ae88e04646a96f32f8c36a7893c548")
    version("0.8.0", sha256="864aa46b5a4475c70195bd3728d32224f5b5ae1c7dd9c70646ef1387b4b0b04b")
    version("0.7.2", sha256="56d92604f1bb60bb3dbd7dc7c7dc21502d10b3474b8b905ce29ce06db6a26e45")
    version("0.7.1", sha256="8b866b775106c712a0c5532775a00941d293a4807cffae8dbcca1e03f54ce1ff")
    version("0.7.0", sha256="518966801e4402667e77915c2dc7cf1a178a80e22ff253204a837f207a87fcde")
    version("0.6.2", sha256="d46cb98795f2c1ccdf2b081e02d9d74b659063679a80beb001ad17d482a60e17")
    version("0.6.1", sha256="af179a4047d473059beebc4b9d09763e80d8f7dcf4ae75670bc3dd912c92d6f5")
    version("0.6.0", sha256="07ec7a19c3a27c4cca88288f9e9477a62cd0b54bd43c4a77f497505ddadc72ed")
    version("0.5.3", sha256="1094581a30ec069965f4e3e67d60262570cc3dd016adc62073bc24347b14270c")
    version("0.5.2", sha256="8e9de1e012dd65fc4a9eec8af4aa2bf6782767130a5d8e1c1e342b7d658280fe")
    version("0.5.1", sha256="e74b1209517682075933f757d646b73040d09fe39ee3e9e4cd398407dd0902d2")
    version("0.5.0", sha256="04cc2eeb2e7ce1916674cea03a7d75a59d583ddb779d5104e103a2798a283ce9")
    version("0.4.38", sha256="ca1e63c488d505b9c92e81499e8b06cc1977319c50d64a0e58adbd2dae1a625c")
    version("0.4.37", sha256="17a8444a931f26edda8ccbc921ab71c6bf46857287b1db186deebd357e526870")
    version("0.4.36", sha256="442bfdf491b509995aa160361e23a9db488d5b97c87e6648cc733501b06eda77")
    version("0.4.35", sha256="65e086708ae56670676b7b2340ad82b901d8c9993d1241a839c8990bdb8d6212")
    version("0.4.34", sha256="d3a75ad667772309ade81350fa70c4a78028a920028800282e46d8383c0ee6bb")
    version("0.4.33", sha256="122a806e80fc1cd7d8ffaf9620701f2cb8e4fe22271c2cec53a9c60b30bd4c31")
    version("0.4.32", sha256="3fe36d596e4d640443c0a5c533845c74fbc4341e024d9bb1cd75cb49f5f419c2")
    version("0.4.31", sha256="022ea1347f9b21cbea31410b3d650d976ea4452a48ea7317a5f91c238031bf94")
    version("0.4.30", sha256="0ef9635c734d9bbb44fcc87df4f1c3ccce1cfcfd243572c80d36fcdf826fe1e6")
    version("0.4.29", sha256="3a8005f4f62d35a5aad7e3dbd596890b47c81cc6e34fcfe3dcb93b3ca7cb1246")
    version("0.4.28", sha256="4dd11577d4ba5a095fbc35258ddd4e4c020829ed6e6afd498c9e38ccbcdfe20b")
    version("0.4.27", sha256="c2c82cd9ad3b395d5cbc0affa26a2938e52677a69ca8f0b9ef9922a52cac4f0c")
    version("0.4.26", sha256="ddc14da1eaa34f23430d40ad9b9585088575cac439a2fa1c6833a247e1b221fd")
    version("0.4.25", sha256="fc1197c401924942eb14185a61688d0c476e3e81ff71f9dc95e620b57c06eec8")
    version("0.4.24", sha256="c4e6963c2c36f634a9a1765e476a1ed4e6c4a7954465ebf72e29f344c28ddc28")
    version("0.4.23", sha256="e4c06d62ba54becffd91abc862627b8b11b79c5a77366af8843b819665b6d568")
    version("0.4.21", sha256="8d57f66d00b9c0b824b1eff84adda5b765a412b3f316ef7c773632d1edbf9477")
    version("0.4.20", sha256="058410d2bc12f7562c7b01e0c8cd587cb68059c12f78bc945055e5ddc445f5fd")
    version("0.4.19", sha256="51242b217a1f82474e42d24f09ed5dedff951eeb4579c6e49e706d1adfd6949d")
    version("0.4.16", sha256="85c8bc050abe0a2cf62e8cfc7edb4904dd3807924b5714ec6277f291c576b5ca")
    version("0.4.14", sha256="9f309476a8f6337717b059b8d10b5859b4134c30cf8f1220bb70379b5e2744a4")
    version("0.4.11", sha256="bdfc45f33970beba5caf28d061668a4863f05994deea26791db50ea605fc2e36")
    version("0.4.7", sha256="0578d5dd5035b5225cadb6a62ca5f93dd76b70292268502fc01a0fd9ca7001d0")
    version("0.4.6", sha256="2c9bf8962815bc54ef524e33dc8eda9d165d379fe87e0df210f316adead27787")
    version("0.4.4", sha256="881f402c7983b56b185e182d5315dd64c9f5320be96213d0415996ece1826806")
    version("0.4.3", sha256="2104735dc22be2b105e5517bd5bc6ae97f40e8e9e54928cac1585c6112a3d910")

    variant("cuda", default=True, description="Build with CUDA enabled")
    variant("nccl", default=True, description="Build with NCCL enabled", when="+cuda")

    # docs/installation.md (Compatible with)
    with when("+cuda"):
        depends_on("cuda@12.1:", when="@0.4.26:")
        depends_on("cuda@11.8:", when="@0.4.11:")
        depends_on("cuda@11.4:", when="@0.4.0:0.4.7")
        depends_on("cudnn@9.10.2:9", when="@0.11.2:")
        depends_on("cudnn@9.8:9", when="@0.7.1:")
        depends_on("cudnn@9.1:9", when="@0.4.31:0.7.0")
        depends_on("cudnn@9", when="@0.4.29:0.4.30")
        depends_on("cudnn@8.9:8", when="@0.4.26:0.4.28")
        depends_on("cudnn@8.8:8", when="@0.4.11:0.4.25")
        depends_on("cudnn@8.2:8", when="@0.4:0.4.7")

    with when("+nccl"):
        depends_on("nccl@2.18:", when="@0.4.26:")
        depends_on("nccl@2.16:", when="@0.4.18:")
        depends_on("nccl")

    with when("+rocm"):
        for pkg_dep in rocm_dependencies:
            depends_on(f"{pkg_dep}@6:", when="@0.4.28:")
            depends_on(f"{pkg_dep}@6.3:", when="@0.6:")
            depends_on(f"{pkg_dep}@:6", when="@:0.7")
            depends_on(f"{pkg_dep}@7.2:", when="@0.10.2:")
            depends_on(pkg_dep)
        depends_on("rocprofiler-register", when="^hip@6.2:")
        depends_on("hipblas-common", when="^hip@6.3:")
        depends_on("hsakmt-roct", when="^hip@:6.2")
        depends_on("llvm-amdgpu")
        depends_on("rocprofiler-sdk", when="@0.8.1:")
        depends_on("rocm-smi-lib", when="@0.11:0.11.1")
        depends_on("amdsmi", when="@0.11.2:")
        depends_on("libdrm", when="@0.12:")
        # ar, nm, objcopy etc. of the ROCm crosstool
        depends_on("binutils", type="build", when="@0.12.1")
        depends_on("numactl", when="@0.12:")
        depends_on("py-nanobind")

    with default_args(type="build"):
        depends_on("c")
        depends_on("cxx")
        # to build vendored LAPACK
        depends_on("fortran", when="@0.12.2:")

        # Bazel tends to be backwards-compatible within major versions
        # .bazelversion
        depends_on("bazel@9.3.1:9", when="@0.12.1:")
        depends_on("bazel@9.2.0:9", when="@0.12.0")
        depends_on("bazel@8.7.0:8", when="@0.11.2")
        depends_on("bazel@7.7.1:7", when="@0.11.1")
        depends_on("bazel@7.7.0:7", when="@0.8.1:0.11.0")
        depends_on("bazel@7.4.1:7", when="@0.5.3:0.8.0")
        depends_on("bazel@6.5.0:6", when="@0.4.28:0.5.2")
        depends_on("bazel@6.1.2:6", when="@0.4.11:0.4.27")
        depends_on("bazel@5.1.1:5", when="@0.3.7:0.4.10")

        # jaxlib/setup.py
        depends_on("py-setuptools")

        # build/build.py
        depends_on("py-build", when="@0.4.14:")

        # XLA requires xxd?
        depends_on("xxd-standalone", when="@0.9:")

    with default_args(type=("build", "run")):
        # Based on PyPI wheels
        depends_on("python@3.12:", when="@0.11:")
        depends_on("python@3.11:", when="@0.7:")
        depends_on("python@3.10:", when="@0.4.31:")
        depends_on("python@3.9:", when="@0.4.14:")
        depends_on("python@3.8:", when="@0.4.6:")
        depends_on("python@:3.15")
        depends_on("python@:3.14", when="@:0.11.0")
        depends_on("python@:3.13", when="@:0.7.0")
        depends_on("python@:3.12", when="@:0.4.33")
        depends_on("python@:3.11", when="@:0.4.16")
        depends_on("python@:3.12", when="@:0.10 +rocm")

        # jaxlib/setup.py
        depends_on("py-numpy@2:", when="@0.7.2:")
        depends_on("py-numpy@1.26:", when="@0.6.2:")
        depends_on("py-numpy@1.25:", when="@0.5:")
        depends_on("py-numpy@1.24:", when="@0.4.31:")
        depends_on("py-numpy@1.22:", when="@0.4.14:")
        depends_on("py-numpy@1.21:", when="@0.4.7:")
        depends_on("py-numpy@1.20:", when="@0.3:")
        # https://github.com/google/jax/issues/19246
        depends_on("py-numpy@:1", when="@:0.4.25")
        depends_on("py-ml-dtypes@0.7:", when="@0.12.2:")
        depends_on("py-ml-dtypes@0.5:", when="@0.6.2:")
        depends_on("py-ml-dtypes@0.4:", when="@0.4.29")
        depends_on("py-ml-dtypes@0.2:", when="@0.4.14:")
        depends_on("py-ml-dtypes@0.1:", when="@0.4.9:")
        depends_on("py-ml-dtypes@0.0.3:", when="@0.4.7:")

        # Historical dependencies
        depends_on("py-scipy@1.14:", when="@0.10:0.12.1")
        depends_on("py-scipy@1.13:", when="@0.7.2:0.9")
        depends_on("py-scipy@1.12:", when="@0.6.2:0.7.1")
        depends_on("py-scipy@1.11.1:", when="@0.5:0.6.1")
        depends_on("py-scipy@1.10:", when="@0.4.31:0.4")
        depends_on("py-scipy@1.9:", when="@0.4.19:0.4.30")
        depends_on("py-scipy@1.7:", when="@0.4.7:0.4.18")
        depends_on("py-scipy@1.5:", when="@:0.4.6")

    patch(
        "https://github.com/jax-ml/jax/pull/39881.patch?full_index=1",
        sha256="960a10a4530eadb65c8c894d43aa1b1d9095c01bfc5e7e96a47c8c2df2aba048",
        when="@0.10.1:0.11.0",
    )
    # jax#39881 fixes abseil-cpp#2071 only via a bzlmod override in MODULE.bazel,
    # but jaxlib builds with --noenable_bzlmod, so com_google_absl is actually
    # resolved through XLA's WORKSPACE-based tf_http_archive instead. Apply the
    # same fix along that path.
    patch("absl-raw-hash-set-workspace.patch", when="@0.10.1:0.11.0")
    patch(
        "https://github.com/jax-ml/jax/commit/0899e024c68254ec520006f51511f9a5e696dc17.patch?full_index=1",
        sha256="c2509251a8708baf55e56c54fffc1725925720ff2365a0a186764f5dc50e611b",
        when="@0.8.1:0.8",
    )
    patch(
        "https://github.com/jax-ml/jax/commit/a24ae9e9d5380d074058fb862043182327f4547f.patch?full_index=1",
        sha256="2455043e7a412f5c661dfa6a55f145addbe6b0ad53f385a72caee59a4bd1ef72",
        when="@0.7.0",
    )
    patch(
        "https://github.com/jax-ml/jax/commit/f62af6457a6cc575a7b1ada08d541f0dd0eb5765.patch?full_index=1",
        sha256="d3b7ea2cfeba927e40a11f07e4cbf80939f7fe69448c9eb55231a93bd64e5c02",
        when="@0.4.36:0.4.38",
    )
    patch(
        "https://github.com/jax-ml/jax/commit/7bbba40cd42aa47a6880308469b56294c1f3512c.patch?full_index=1",
        sha256="9d6977bc32046600bf8b15863251283fe7546896340367a7f14e3dccf418b4fe",
        when="@0.4.36:0.4.37",
    )
    patch(
        "https://github.com/google/jax/commit/612d4d500132f8ae2fca313ec1f21acb18eae78e.patch?full_index=1",
        sha256="4dfb9f32d4eeb0a0fb3a6f4124c4170e3fe49511f1b768cd634c78d489962275",
        when="@:0.4.25",
    )

    # Might be able to be applied to earlier versions
    # backports https://github.com/abseil/abseil-cpp/pull/1732
    patch("jaxxlatsl.patch", when="@0.4.28:0.4.32 target=aarch64:")

    patch(
        "https://github.com/openxla/xla/commit/d4a61075c1eba08e4f419e7d7572c75685796dfe.patch?full_index=1",
        sha256="0c953475f54ec1c7f64e4191344c7e1a47bd8d1c00854118a0a0664101904940",
        when="@0.11.1 +rocm",
        working_dir="xla",
    )
    # https://github.com/openxla/xla/pull/52224
    # Teach the bzlmod XLA pin to merge TF_ROCM_SYSDEPS_PATHS under lib/rocm_sysdeps.
    # For 0.12.1 also take the crosstool's binutils directory from GCC_HOST_COMPILER_PREFIX.
    patch("rocm-sysdeps.patch", when="@0.12.0 +rocm")
    patch("rocm-sysdeps-0.12.1.patch", when="@0.12.1 +rocm")

    with when("@0.7.1:"):
        with default_args(msg="Clang is the only acceptable compiler."):
            requires("%c,cxx=llvm", when="platform=linux")
            # Order here is important. Place the most common compiler first so that the
            # concretizer will not try to use v0.7.0 to avoid taking a penalty on requirements
            requires("%c,cxx=apple-clang", "%c,cxx=llvm", when="platform=darwin")

    conflicts(
        "cuda_arch=none",
        when="+cuda",
        msg="Must specify CUDA compute capabilities of your GPU, see "
        "https://developer.nvidia.com/cuda-gpus",
    )

    # https://github.com/google/jax/issues/19992
    conflicts("@0.4.4:", when="target=ppc64le:")

    # Fails to build with freshly released CUDA (#48708).
    conflicts("^cuda@12.8:", when="@:0.4.31")

    # Same as https://github.com/tensorflow/tensorflow/issues/70199
    # (-mavx512fp16 exists in gcc@12:)
    conflicts("%gcc@:11", when="@0.5:")

    resource(
        name="xla",
        url="https://github.com/ROCm/xla/archive/07543ab117699a57c1267b453a62f89b1d5953fd.tar.gz",
        sha256="cee377479654201c61cc3f230d89603cd589525fea2faf44564a23c70ba1448d",
        expand=True,
        destination="",
        placement="xla",
        when="@0.4.38:0.5.2 +rocm",
    )
    resource(
        name="xla",
        url="https://github.com/openxla/xla/archive/dcf304bc5dca1932b99f740b911dbd73631a1a69.tar.gz",
        sha256="4c89ecfff5a662a6edfb4e2d403fedf55be40a3a0079e3c2f8ba47b37c16eaab",
        expand=True,
        destination="",
        placement="xla",
        when="@0.11.1 +rocm",
    )

    def url_for_version(self, version):
        url = "https://github.com/jax-ml/jax/archive/refs/tags/{}-v{}.tar.gz"
        if version >= Version("0.4.33"):
            name = "jax"
        else:
            name = "jaxlib"
        return url.format(name, version)

    def setup_build_environment(self, env: EnvironmentModifications) -> None:
        spec = self.spec
        if spec.satisfies("@0.4.38: +rocm") and not spec["hip"].external:
            env.set("LLVM_PATH", spec["llvm-amdgpu"].prefix)
            transitive_rocm_dependencies = [
                "hipblas-common",
                "rocprofiler-register",
                "hsakmt-roct",
                "rocprofiler-sdk",
                "rocm-smi-lib",
                "amdsmi",
            ]
            for pkg_dep in transitive_rocm_dependencies:
                if self.spec.satisfies(f"^{pkg_dep}"):
                    rocm_dependencies.append(pkg_dep)
            for pkg_dep in rocm_dependencies:
                env.prepend_path("TF_ROCM_MULTIPLE_PATHS", spec[pkg_dep].prefix)
                env.prune_duplicate_paths("TF_ROCM_MULTIPLE_PATHS")

            if spec.satisfies("@0.12.0:"):
                # XLA looks for these under lib/rocm_sysdeps. Their prefixes are
                # merged there from TF_ROCM_SYSDEPS_PATHS.
                for dep in ("libdrm", "numactl"):
                    env.prepend_path("TF_ROCM_SYSDEPS_PATHS", spec[dep].prefix)
                env.prune_duplicate_paths("TF_ROCM_SYSDEPS_PATHS")

            if spec.satisfies("@0.11:"):
                # xla is not compatible with multiple ROCm paths if a singular ROCM_PATH is set
                # The HIPCC flags also pass --rocm-path so unset them as well
                env.unset("HIPCC_COMPILE_FLAGS_APPEND")
                env.unset("HIPCC_LINK_FLAGS_APPEND")
                env.unset("ROCM_PATH")

    def setup_run_environment(self, env: EnvironmentModifications) -> None:
        if "+cuda" in self.spec:
            libs = find_libraries(
                "libcupti", root=self.spec["cuda"].prefix, shared=True, recursive=True
            )
            for libdir in libs.directories:
                env.append_path("LD_LIBRARY_PATH", libdir)

            env.set("XLA_FLAGS", f"--xla_gpu_cuda_data_dir={self.spec['cuda'].prefix}")

    def install(self, spec, prefix):
        # https://jax.readthedocs.io/en/latest/developer.html
        args = ["build/build.py"]

        if spec.satisfies("@0.4.36:"):
            args.append("build")

            if spec.satisfies("+cuda"):
                args.append("--wheels=jaxlib,jax-cuda-plugin,jax-cuda-pjrt")
            elif spec.satisfies("+rocm"):
                args.append("--wheels=jaxlib,jax-rocm-plugin,jax-rocm-pjrt")
            else:
                args.append("--wheels=jaxlib")

        if spec.satisfies("@0.7.1:"):
            args.append(f"--clang_path={spack_cc}")
        elif spec.satisfies("@0.4.32:0.7.0"):
            if spec.satisfies("%c,cxx=llvm") or spec.satisfies("%c,cxx=apple-clang"):
                args.append("--use_clang=true")
            else:
                args.append("--use_clang=false")

        if "+cuda" in spec:
            capabilities = CudaPackage.compute_capabilities(spec.variants["cuda_arch"].value)
            args.append(f"--cuda_compute_capabilities={','.join(capabilities)}")
            if spec.satisfies("@:0.4.35"):
                args.append("--enable_cuda")
            if spec.satisfies("@0.4.32:"):
                pass
                # CUDA file hierarchy does not match what XLA expects, use vendored CUDA for now
                # https://github.com/jax-ml/jax/issues/23689
                # args.extend(
                #     [
                #         f"--bazel_options=--repo_env=LOCAL_CUDA_PATH={spec['cuda'].prefix}",
                #         f"--bazel_options=--repo_env=LOCAL_CUDNN_PATH={spec['cudnn'].prefix}",
                #     ]
                # )
            else:
                args.extend(
                    [f"--cuda_path={spec['cuda'].prefix}", f"--cudnn_path={spec['cudnn'].prefix}"]
                )

        if "+nccl" in spec and spec.satisfies("@0.4.32:"):
            args.append(f"--bazel_options=--repo_env=LOCAL_NCCL_PATH={spec['nccl'].prefix}")

        if "+rocm" in spec:
            if spec.satisfies("@:0.10"):
                args.append(f"--rocm_path={self.spec['hip'].prefix}")
            if spec.satisfies("@:0.4.35"):
                args.append("--enable_rocm")
            if spec.satisfies("@0.11.2:"):
                args.append(
                    "--bazel_options=--extra_toolchains=@local_config_rocm//crosstool:toolchain-linux-x86_64"
                )
            if spec.satisfies("@0.11:"):
                # The host compiler, instead of Ubuntu's clang.
                filter_file(r"/usr/lib/llvm-\d+/bin/clang", spack_cc, "build/rocm/rocm.bazelrc")
                # The crosstool wrapper starts with "#!/usr/bin/env python3".
                path = f"{os.path.dirname(python.path)}:/usr/bin:/bin"
                args.extend(
                    [
                        "--bazel_startup_options=--bazelrc=build/rocm/rocm.bazelrc",
                        "--bazel_options=--config=rocm_clang_local",
                        f"--bazel_options=--action_env=PATH={path}",
                        f"--bazel_options=--host_action_env=PATH={path}",
                        # local_config_clang reads it from the repository environment
                        f"--bazel_options=--repo_env=CLANG_COMPILER_PATH={spack_cc}",
                    ]
                )
            if spec.satisfies("@0.12.1"):
                prefix = spec["binutils"].prefix.bin
                args.append(f"--bazel_options=--repo_env=GCC_HOST_COMPILER_PREFIX={prefix}")
            if spec.satisfies("@0.12:"):
                # Links pass -fuse-ld=lld, which Bazel does not find on PATH.
                lld = join_path(spec["llvm-amdgpu"].prefix.bin, "ld.lld")
                args.append(f"--bazel_options=--host_linkopt=-fuse-ld={lld}")
                args.append(f"--bazel_options=--linkopt=-fuse-ld={lld}")
            if spec.satisfies("@0.4.38:") and not spec["hip"].external:
                args.append("--bazel_options=--@local_config_rocm//rocm:rocm_path_type=multiple")
            if spec.satisfies("@0.4.38:0.5.2"):
                args.append(
                    f"--bazel_options=--override_repository=xla={self.stage.source_path}/xla"
                )
            elif spec.satisfies("@0.11.1"):
                args.append(f"--local_xla_path={self.stage.source_path}/xla")
            amdgpu_targets = ",".join(self.spec.variants["amdgpu_target"].value)
            args.append(f"--bazel_options=--repo_env=TF_ROCM_AMDGPU_TARGETS={amdgpu_targets}")

        args.extend(
            [
                f"--bazel_options=--jobs={make_jobs}",
                "--bazel_startup_options=--nohome_rc",
                "--bazel_startup_options=--nosystem_rc",
            ]
        )

        python(*args)

        for whl in glob.glob(join_path("dist", "*.whl")):
            pip(*PythonPipBuilder.std_args(), f"--prefix={self.prefix}", whl)
