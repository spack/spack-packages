# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

import os
import re
import subprocess

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage
from spack_repo.builtin.build_systems.cuda import CudaPackage
from spack_repo.builtin.build_systems.rocm import ROCmPackage

from spack.package import *


def slingshot_network():
    return os.path.exists("/opt/cray/pe") and (
        os.path.exists("/lib64/libcxi.so") or os.path.exists("/usr/lib64/libcxi.so")
    )


@memoized
def is_CrayEX():
    # Credit to upcxx package for this hpe-cray-ex detection function
    if host_platform().name == "linux":
        target = os.environ.get("CRAYPE_NETWORK_TARGET")
        if target in ["ofi", "ucx"]:  # normal case
            return True
        elif target is None:  # but some systems lack Cray PrgEnv
            fi_info = which("fi_info")
            if (
                fi_info
                and fi_info("-l", output=str, error=str, fail_on_error=False).find("cxi") >= 0
            ):
                return True
    return False


class Chapel(AutotoolsPackage, CudaPackage, ROCmPackage):
    """Chapel is a modern programming language that is parallel, productive,
    portable, scalable and open-source. The Chapel package comes with many
    options in the form of variants, most of which can be left unset to allow
    Chapel's built-in scripts to determine the proper values based on the environment."""

    homepage = "https://chapel-lang.org/"

    url = "https://github.com/chapel-lang/chapel/releases/download/2.3.0/chapel-2.3.0.tar.gz"
    git = "https://github.com/chapel-lang/chapel.git"

    test_requires_compiler = True

    # TODO: Re-enable these once we add determine_version and determine_variants
    # executables = ["^chpl$", "^chpldoc$", "^mason$"]

    # A list of GitHub accounts to notify when the package is updated.
    # TODO: add chapel-project github account
    maintainers("arezaii", "bonachea", "arifthpe", "bradcray")

    tags = ["e4s"]

    # See https://spdx.org/licenses/ for a list.
    license("Apache-2.0")

    version("main", branch="main")

    version("2.11.0", sha256="f2d1da4c61eeb3d94e5b24710689fd40c167f2c81a123a90bde7b5d063562884")
    version("2.10.0", sha256="55234b391e32757fbdcf78a4c9517a1f0f8075e4d73a68005fc4ac251ef6b5d4")
    version("2.9.0", sha256="d91ececfc070f0e94c979dd08cdd3f6da84db4ee48fe06f3187ad259ea9553e7")

    with default_args(deprecated=True):
        version("2.8.0", sha256="80e8c3018e33e49674c7a2542e062547ea41d64d6595edb3b799e90c88f963f8")
        version("2.7.0", sha256="5e3269babdae334c80fc3f25114698fdfe53e84ea06626af22d2b54eeb75bee6")
        version("2.6.0", sha256="e469c35be601cf1f59af542ab885e8a14aa2b087b79af0d5372a4421976c74b6")
        version("2.5.0", sha256="020220ca9bf52b9f416e9a029bdc465bb1f635c1e274c6ca3c18d1f83e41fce1")
        version("2.4.0", sha256="a51a472488290df12d1657db2e7118ab519743094f33650f910d92b54c56f315")
        version("2.3.0", sha256="0185970388aef1f1fae2a031edf060d5eac4eb6e6b1089e7e3b15a130edd8a31")
        version("2.2.0", sha256="bb16952a87127028031fd2b56781bea01ab4de7c3466f7b6a378c4d8895754b6")
        version("2.1.0", sha256="72593c037505dd76e8b5989358b7580a3fdb213051a406adb26a487d26c68c60")
        version("2.0.1", sha256="19ebcd88d829712468cfef10c634c3e975acdf78dd1a57671d11657574636053")
        version("2.0.0", sha256="b5387e9d37b214328f422961e2249f2687453c2702b2633b7d6a678e544b9a02")

    sanity_check_is_dir = ["bin", join_path("lib", "chapel"), join_path("share", "chapel")]
    sanity_check_is_file = [join_path("bin", "chpl")]

    patch("fix_spack_cc_wrapper_in_cray_prgenv.patch", when="@2.0.0:2.7")
    patch("fix_spack_cc_wrapper_in_cray_prgenv_2.8.patch", when="@2.8:")
    patch("fix_chpl_shared_lib_path.patch", when="@2.1.1:2.2 +python-bindings")  # PR 26388
    patch("fix_chpl_shared_lib_path_2.3.patch", when="@2.2.1:2.3 +python-bindings")  # PR 26388
    patch("fix_chpl_line_length.patch", when="@:2.3.0")  # PRs 26357, 26381, 26491
    patch("fix_checkChplInstall.patch", when="@:2.3.0")  # PR 26317
    patch("fix_llvm_include_path_2.3.patch", when="@=2.3.0 llvm=bundled")  # PR 26402
    patch(
        "https://github.com/chapel-lang/chapel/pull/27365.patch?full_index=1",
        when="@2.2:2.5",
        sha256="1e49e48eb838c38db5b81ca4859e566067a61d537269e35a6a356edb76d3c86b",
    )
    # Fix CUDA 12.9 deprecation warnings
    with when("@2.8"):
        patch(
            "https://github.com/chapel-lang/chapel/pull/28795.patch?full_index=1",
            sha256="050ec846beaf836b026b23524f613b3eac8e74a11b8d86768a74fa4f07cc610c",
        )
        patch(
            "https://github.com/chapel-lang/chapel/commit/ab76ba2fe8cedb238be25f58ecc09a7ea7002d1d.patch?full_index=1",
            sha256="61c65175ff62a6a7e912e7a0e353bb58849fd9eb35e1dd92957e1d74ff6ae2ed",
        )

    launcher_names = (
        "amudprun",
        "aprun",
        "gasnetrun_ibv",
        "gasnetrun_mpi",
        "mpirun4ofi",
        "lsf-gasnetrun_ibv",
        "pals",
        "pbs-aprun",
        "pbs-gasnetrun_ibv",
        "slurm-gasnetrun_ibv",
        "slurm-gasnetrun_mpi",
        "slurm-gasnetrun_ofi",
        "slurm-srun",
        "smp",
        "none",
        "unset",
    )

    # TODO: revise this list of mappings, probably need more logic for cce, see upc++
    compiler_map = {
        "aocc": "clang",
        "apple-clang": "clang",
        "arm": "clang",
        "clang": "clang",
        "cce": "cray-prgenv-cray",
        "dpcpp": "intel",
        "gcc": "gnu",
        "intel": "intel",
        "llvm": "clang",
        "oneapi": "intel",
        "rocmcc": "clang",
        "unset": "unset",
    }

    cpu_options = (
        "native",
        "none",
        "unknown",
        "unset",
        "aarch64",
        "barcelona",
        "bdver1",
        "bdver2",
        "bdver3",
        "bdver4",
        "broadwell",
        "core2",
        "haswell",
        "ivybridge",
        "k8",
        "k8sse3",
        "nehalem",
        "sandybridge",
        "skylake",
        "thunderx",
        "thunderx2t99",
        "westmere",
    )

    # TODO: add other package dependencies
    package_module_dict = {
        "curl": "curl",
        "hdf5": "hdf5+hl~mpi",
        "libevent": "libevent",
        "protobuf": "protobuf",
        "ssl": "openssl",
        "yaml": "libyaml",
        "zmq": "libzmq",
    }

    platform_opts = (
        "cray-cs",
        "cray-xc",
        "cygwin32",
        "cygwin64",
        "darwin",
        "hpe-apollo",
        "hpe-cray-ex",
        "hpe-cray-xd",
        "linux32",
        "linux64",
        "netbsd32",
        "netbsd64",
        "pwr6",
        "unset",
    )

    variant(
        "atomics",
        values=("unset", "cstdlib", "intrinsics", "locks"),
        default="unset",
        description="Select atomics implementation",
        multi=False,
    )

    # TODO: refactor this somehow, this is a separate documentation tool, not a variant of chapel
    variant("chpldoc", default=False, description="Build chpldoc in addition to chpl")

    variant("mason", default=False, description="Enable Mason package manager support")

    variant("developer", default=False, description="Enable Chapel developer mode")

    variant(
        "comm",
        default="none",
        description="Build Chapel with multi-locale support",
        values=("gasnet", "none", "ofi", "ugni"),
    )

    variant(
        "comm_ofi_oob",
        values=("sockets", "mpi", "pmi2", "unset"),
        default="unset",
        description="Select out-of-band support (CHPL_COMM_OFI_OOB)",
        multi=False,
        when="@2.2: comm=ofi",
    )

    variant(
        "comm_substrate",
        default="unset",
        description="Build Chapel with GASNet multi-locale support using the "
        "supplied CHPL_COMM_SUBSTRATE",
        values=("ibv", "ofi", "udp", "smp", "unset"),
        multi=False,
        sticky=True,  # never allow the concretizer to choose this
        when="comm=gasnet",
    )

    variant(
        "pshm",
        default=False,
        description="Build Chapel with fast shared-memory comms between co-locales",
        when="comm=gasnet",
    )

    # Chapel depends on GASNet whenever comm=gasnet.
    # The default (and recommendation) is to use the embedded copy of GASNet.
    # This variant allows overriding with a particular version of GASNet sources,
    # although this is not officially supported and some combinations might be rejected.
    variant(
        "gasnet",
        description="Control the GASNet library version used",
        default="bundled",
        values=("bundled", "spack"),
        multi=False,
        when="comm=gasnet",
    )

    variant(
        "gasnet_segment",
        default="unset",
        description="Build Chapel with multi-locale support using the "
        "supplied CHPL_GASNET_SEGMENT",
        values=("everything", "fast", "large", "unset"),
        multi=False,
        when="comm=gasnet",
    )

    variant(
        "gmp",
        description="Build with gmp support",
        default="spack",
        values=("bundled", "none", "spack"),
        multi=False,
    )

    variant(
        "gpu_mem_strategy",
        description="The memory allocation strategy for GPU data",
        values=("array_on_device", "unified_memory"),
        default="array_on_device",
        multi=False,
    )

    variant(
        "host_arch",
        description="Host architecture of the build machine",
        values=("x86_64", "aarch64", "arm64", "unset"),
        default="unset",
        multi=False,
    )

    variant(
        "host_jemalloc",
        values=("bundled", "none", "spack", "unset"),
        default="unset",
        multi=False,
        description="Selects between no jemalloc, bundled jemalloc, or spack supplied jemalloc",
    )

    variant(
        "host_mem",
        values=("cstdlib", "jemalloc"),
        default="jemalloc",
        description="Memory management layer for the chpl compiler",
        multi=False,
    )

    variant(
        "host_platform",
        description="Host platform",
        default="unset",
        values=platform_opts,
        multi=False,
    )

    variant(
        "hwloc",
        description="Build with hwloc support",
        default="bundled",
        values=(
            "bundled",
            "none",
            # CHPL_HWLOC=system existed back to at least 2017,
            # but it was buggy and unsupported until version 2.1
            conditional("spack", when="@2.1:"),
        ),
        multi=False,
    )

    variant(
        "launcher",
        values=launcher_names,
        default="unset",
        description="Launcher to use for running Chapel programs",
        multi=False,
    )

    variant(
        "lib_pic",
        values=("none", "pic"),
        default="none",
        description="Build position-independent code suitable for shared libraries",
    )

    variant(
        "libfabric",
        default="unset",
        description="Control the libfabric version used for multi-locale communication",
        values=("bundled", "spack", "unset"),
        multi=False,
        when="comm=ofi",
    )

    variant(
        "libfabric",
        default="unset",
        description="Control the libfabric version used for multi-locale communication",
        values=("bundled", "spack", "unset"),
        multi=False,
        when="comm=gasnet comm_substrate=ofi",
    )

    requires(
        "^libfabric" + (" fabrics=cxi" if slingshot_network() else ""),
        when="libfabric=spack",
        msg="libfabric requires cxi fabric provider on HPE-Cray EX machines",
    )

    variant(
        "llvm",
        default="spack",
        sticky=True,
        description="LLVM backend type. The 'spack' value can use an external "
        "source of LLVM or let spack build a version if no LLVM installs were "
        "previously detected by 'spack external find'",
        values=("bundled", "none", "spack"),
    )

    variant(
        "python-bindings",
        description="Also build the Python bindings for Chapel frontend (requires LLVM)",
        default=False,
        when="@2.2:",
    )

    variant(
        "re2",
        description="Build with re2 support",
        default="bundled",
        values=("bundled", "none"),
        multi=False,
    )

    variant(
        "target_arch",
        description="Target architecture for cross compilation",
        default="unset",
        values=("x86_64", "aarch64", "arm64", "unset"),
        multi=False,
    )

    variant(
        "target_cpu",
        values=cpu_options,
        description="Indicate that the target executable should be specialized "
        "to the given architecture when using --specialize (and --fast).",
        default="unset",
        multi=False,
    )

    variant(
        "target_platform",
        description="Target platform for cross compilation",
        default="unset",
        values=platform_opts,
        multi=False,
    )

    variant(
        "tasks",
        description="Select tasking layer for intra-locale parallelism",
        default="qthreads",
        values=("fifo", "qthreads"),
        multi=False,
    )

    variant(
        "timers",
        description="Select timers implementation",
        default="unset",
        values=("generic", "unset"),
        multi=False,
    )

    variant(
        "unwind",
        description="Build with unwind library for stack tracing",
        default="none",
        values=("bundled", "none", "spack"),
        multi=False,
    )

    # Add dependencies for package modules
    for variant_name, dep in package_module_dict.items():
        variant(
            variant_name,
            description="Build with support for the Chapel {0} package module".format(
                variant_name
            ),
            default=True,
        )
        depends_on(dep, when="+{0}".format(variant_name), type=("build", "link", "run", "test"))

    # TODO: for CHPL_X_CC and CHPL_X_CXX, can we capture an arbitrary path, possibly
    # with arguments?
    # NOTE: this list should include all vars potentially set by this spackage in
    # setup_run_environment that potentially affect the build, otherwise executing
    # `spack load chapel` may contaminate a subsequent `spack install chapel`.
    chpl_env_vars = [
        "CHPL_ATOMICS",
        "CHPL_AUX_FILESYS",
        "CHPL_COMM",
        "CHPL_COMM_OFI_OOB",
        "CHPL_COMM_SUBSTRATE",
        "CHPL_CUDA_PATH",
        "CHPL_DEVELOPER",
        "CHPL_GASNET_SEGMENT",
        "CHPL_GMP",
        "CHPL_GPU",
        "CHPL_GPU_ARCH",
        "CHPL_GPU_MEM_STRATEGY",
        "CHPL_HOME",
        "CHPL_HOST_ARCH",
        "CHPL_HOST_CC",
        "CHPL_HOST_COMPILER",
        "CHPL_HOST_CXX",
        "CHPL_HOST_JEMALLOC",
        "CHPL_HOST_MEM",
        "CHPL_HOST_PLATFORM",
        "CHPL_HWLOC",
        "CHPL_LAUNCHER",
        "CHPL_LIB_PIC",
        "CHPL_LIBFABRIC",
        "CHPL_LLVM",
        "CHPL_LLVM_CONFIG",
        "CHPL_LLVM_SUPPORT",
        "CHPL_LLVM_VERSION",
        "CHPL_LOCALE_MODEL",
        "CHPL_MAKE",
        "CHPL_MAKE_THIRD_PARTY",
        "CHPL_MEM",
        "CHPL_RE2",
        "CHPL_ROCM_PATH",
        "CHPL_SANITIZE",
        "CHPL_SANITIZE_EXE",
        "CHPL_TARGET_ARCH",
        "CHPL_TARGET_CC",
        "CHPL_TARGET_COMPILER",
        "CHPL_TARGET_CPU",
        "CHPL_TARGET_CXX",
        "CHPL_TARGET_PLATFORM",
        "CHPL_TASKS",
        "CHPL_TIMERS",
        "CHPL_UNWIND",
    ]

    conflicts("platform=windows")  # Support for windows is through WSL only

    # Ensure GPU support is Sticky: never allow the concretizer to choose this
    variant("rocm", default=False, sticky=True, description="Enable AMD ROCm GPU support")
    variant("cuda", default=False, sticky=True, description="Enable Nvidia CUDA GPU support")

    conflicts("+rocm", when="+cuda", msg="Chapel must be built with either CUDA or ROCm, not both")

    # GPU requirements should encode the requirements documented at:
    # https://chapel-lang.org/docs/technotes/gpu.html#requirements

    # CUDA conflicts and dependencies
    with when("+cuda"):
        conflicts("llvm=none", msg="Cuda support requires building with LLVM")
        # Allow using any compilers CUDA considers unsupported, to be able to
        # use recent LLVMs; we will explicitly restrict to using version
        # combinations that Chapel docs state are supported.
        depends_on("cuda +allow-unsupported-compilers")

        depends_on("llvm@16:22", when="llvm=spack ^cuda@11")
        depends_on("llvm@16:", when="llvm=spack ^cuda@12:")
        depends_on("llvm@22:", when="llvm=spack ^cuda@13:")
        requires(
            "^llvm targets=all",
            msg="llvm=spack +cuda requires LLVM support the nvptx target",
            when="llvm=spack",
        )
        conflicts(
            "^llvm@20:",
            when="@:2.5",
            msg="Chapel through 2.5 does not support Nvidia GPUs with LLVM 20+, see "
            "https://github.com/chapel-lang/chapel/issues/27273",
        )

        with when("@:2.8"):
            depends_on("cuda@11:12")
            conflicts("cuda@12.9:", when="@:2.7")  # deprecation warnings otherwise
        with when("@2.9:2.10"):
            # cuda@13.1: explicitly disallowed due to https://github.com/NVIDIA/cccl/issues/7896
            depends_on("cuda@11:13.0")
        with when("@2.11:"):
            depends_on("cuda@11:12,13.0,13.1,13.4")

    # ROCm conflicts and dependencies
    with when("+rocm"):
        conflicts("llvm=none", msg="ROCm support requires building with LLVM")

        conflicts("@:2.1", msg="ROCm support in spack requires Chapel 2.2.0 or later")

        # Chapel restricts the allowable ROCm versions
        with when("@:2.7"):
            depends_on("hsa-rocr-dev@6.0:6.2")
            depends_on("hip@6.0:6.2")
        # ROCm 6.4 is specifically prohibited. Although Chapel allows it
        # (see https://github.com/chapel-lang/chapel/pull/28220), the
        # support is untested; being stricter here to reduce the amount of
        # variables in getting the Spack package to work.
        with when("@2.8"):
            depends_on("hsa-rocr-dev@6.0:6.3,7")
            depends_on("hip@6.0:6.3,7")
        with when("@2.9:2.10"):
            depends_on("hsa-rocr-dev@6.3,7")
            depends_on("hip@6.3,7")
        with when("@2.11:"):
            depends_on("hsa-rocr-dev@6.3,7,10")
            depends_on("hip@6.3,7,10")

        # Chapel requires using the (patched) bundled LLVM for some versions
        # of ROCm.
        # Switching off of hsa-rocr-dev version rather than both it and hip,
        # with the assumption they will always be the same, but if that changes
        # this will need to be adjusted.
        with when("^hsa-rocr-dev@6.0:6.2"):
            requires("llvm=bundled", msg="Chapel ROCm 6.0-6.2 support requires llvm=bundled")
        with when("^hsa-rocr-dev@6.3:6"):
            with when("@2.8"):
                # Either (bundled LLVM) or (system LLVM == 21) is allowed.
                depends_on("llvm@21", when="llvm=spack")
            with when("@2.9:"):
                # Requires LLVM 21. Since from 2.9 onward the bundled LLVM is >
                # 21, this also implies requiring system LLVM.
                requires("llvm=spack", msg="Chapel 2.9+ ROCm 6.3 support requires llvm=spack")
                depends_on("llvm@21")
        with when("^hsa-rocr-dev@7"):
            # For 7.x, we require LLVM 21 or 22.
            # In release 2.8, the bundled LLVM is 19, and the greatest LLVM
            # version supported is 21, so effectively we require _system_ LLVM
            # == 21.
            # In release 2.9, we support up to LLVM 22, but we've encountered
            # some unresolved issues in testing ROCm 7 with LLVM 22, so still
            # require LLVM 21 here. Since in 2.9 the bundled LLVM is 22,
            # require system LLVM 21 in this case as well.
            # In release 2.10 onward, these issues are resolved. Since we
            # already thoroughly tested the Spack package at 2.10 with LLVM 22
            # disallowed, take the conservative approach of leaving it that
            # way, only allowing LLVM 22 for 2.11 onward. In 2.11 the bundled
            # LLVM is 23, so again we must restrict to llvm=spack.
            requires("llvm=spack", msg="Chapel ROCm 7 support requires llvm=spack")
            with when("@2.8:2.10"):
                depends_on("llvm@21")
            with when("@2.11:"):
                depends_on("llvm@21:22")
        with when("^hsa-rocr-dev@10"):
            # Bundled or system LLVM 23 allowed
            depends_on("llvm@23", when="llvm=spack")

        # Workaround for ROCmPackage forcing a dependency on llvm-amdgpu, which
        # provides %rocmcc, which we don't want to use.
        requires(
            *("%" + comp for comp in compiler_map.keys() if comp != "rocmcc" and comp != "unset"),
            policy="any_of",  # any to ensure %clang works
            msg="Chapel ROCm support requires a supported host compiler other than rocmcc",
        )

    conflicts(
        "comm_substrate=unset",
        when="comm=gasnet",
        msg="comm=gasnet requires you to also set comm_substrate= to the appropriate network",
    )

    conflicts(
        "gasnet_segment=everything",
        when="+pshm",
        msg="gasnet_segment=everything does not support +pshm",
    )

    # comm_substrate=udp gasnet_segment=unset defaults to everything,
    # which is incompatible with +pshm
    requires("gasnet_segment=fast", when="+pshm comm_substrate=udp")

    conflicts(
        "^python@3.12:",
        when="@:2.0",
        msg="Chapel versions prior to 2.1.0 may produce SyntaxWarnings with Python >= 3.12",
    )

    conflicts(
        "host_jemalloc=spack",
        when="platform=linux",
        msg="Only bundled jemalloc may be used on Linux systems, see "
        "https://chapel-lang.org/docs/usingchapel/chplenv.html#chpl-host-jemalloc",
    )

    conflicts(
        "host_jemalloc=bundled",
        when="platform=darwin",
        msg="Only system jemalloc may be used on Darwin (MacOS) systems, see "
        "https://chapel-lang.org/docs/usingchapel/chplenv.html#chpl-host-jemalloc",
    )

    conflicts(
        "+python-bindings",
        when="llvm=none",
        msg="Python bindings require building with LLVM, see "
        "https://chapel-lang.org/docs/tools/chapel-py/chapel-py.html#installation",
    )

    for target in ["host", "target"]:
        conflicts(
            f"{target}_platform=hpe-cray-xd",
            when="@:2.4",
            msg="Platform hpe-cray-xd requires Chapel 2.5.0 or later",
        )

    # Add dependencies
    depends_on("c", type="build")  # generated
    depends_on("cxx", type="build")  # generated

    depends_on("doxygen@1.8.17:", when="+chpldoc")

    requires("+chpldoc", when="+mason", msg="Mason requires chpldoc")
    # TODO: what would it take to make `comm` be a multi-valued variant?
    # so even if a user had `comm=ofi +mason`, the concretized spec would be
    # `comm=ofi,none +mason`
    requires("comm=none", when="+mason", msg="Mason requires comm=none")
    requires("re2=bundled", when="+mason", msg="Mason requires re2=bundled")

    # TODO: keep up to date with util/chplenv/chpl_llvm.py
    chpl_llvm_ver_deps = {
        ":2.0.1": "11:17",
        "2.1:2.2": "11:18",
        "2.3:2.4": "11:19",
        "2.5": "11:20",
        "2.6:2.7": "14:20",
        "2.8": "14:21",
        "2.9": "14:22",
        "2.10": "15:22",
        "2.11:": "15:23",
    }
    with when("llvm=spack"):
        depends_on("llvm")
        for chpl_ver_range, llvm_ver_range in chpl_llvm_ver_deps.items():
            requires(
                f"^llvm@{llvm_ver_range}",
                when=f"@{chpl_ver_range}",
                msg=f"Chapel {chpl_ver_range} supports LLVM versions {llvm_ver_range}",
            )

    # This is because certain systems have binutils installed as a system package
    # but do not include the headers. Spack incorrectly supplies those external
    # packages as proper dependencies for LLVM, but then LLVM will fail to build
    # with an error about missing plugin-api.h
    depends_on("binutils+gold+ld+plugins+headers", when="llvm=bundled")

    depends_on("m4", when="gmp=bundled")

    # Runtime dependencies:
    # Note here "run" is run of the Chapel compiler built by this package,
    # but many of these are ALSO run-time dependencies of the executable
    # application built by that Chapel compiler from user-provided sources.
    with default_args(type=("build", "link", "run", "test")):
        depends_on("gmp", when="gmp=spack")
        depends_on("hwloc", when="hwloc=spack")
        depends_on("libfabric", when="libfabric=spack")
        depends_on("libunwind", when="unwind=spack")
        depends_on("jemalloc", when="host_jemalloc=spack")

    depends_on("gasnet conduits=none", when="gasnet=spack")
    depends_on("gasnet@2024.5.0: conduits=none", when="@2.1.0: gasnet=spack")

    with when("+python-bindings"):
        extends("python")

    depends_on("python@3.7:")
    depends_on("cmake@3.16:")
    depends_on("cmake@3.20:", when="llvm=bundled")

    def unset_chpl_env_vars(self, env):
        # Clean the environment from any pre-set CHPL_ variables that affect the build
        for var in self.chpl_env_vars:
            env.unset(var)

    def build(self, spec, prefix):
        with set_env(CHPL_MAKE_THIRD_PARTY=join_path(self.build_directory, "third-party")):
            # print all the explicitly set CHPL_* config variables to assist in debugging
            for var in self.chpl_env_vars:
                tty.info(var + "=" + os.getenv(var, "<unset>"))
            make()
            with set_env(CHPL_HOME=self.build_directory):
                if spec.satisfies("+chpldoc"):
                    make("chpldoc")
                if spec.satisfies("+mason"):
                    make("mason")
                if spec.satisfies("+python-bindings"):
                    make("chapel-py-venv")
                    python("-m", "ensurepip", "--default-pip")
                    python("-m", "pip", "install", "tools/chapel-py")

    def install(self, spec, prefix):
        make("install")
        # We install CMakeLists.txt so we can later lookup the version number
        # if working from a non-versioned release/branch (such as main)
        if not self.is_versioned_release():
            install("CMakeLists.txt", join_path(prefix.share, "chapel"))
        install_tree("doc", join_path(prefix.share, "chapel", self._output_version_short, "doc"))
        install_tree(
            "examples",
            join_path(prefix.share, "chapel", self._output_version_short, "examples"),
        )

    def setup_chpl_platform(self, env):
        if self.spec.variants["host_platform"].value == "unset":
            if is_CrayEX():
                env.set("CHPL_HOST_PLATFORM", "hpe-cray-ex")

    def setup_chpl_compilers(self, env):
        env.set("CHPL_HOST_COMPILER", self.compiler_map[self.spec.compiler.name])
        if (
            self.spec.satisfies("+rocm")
            or self.spec.satisfies("+cuda")
            or self.spec.satisfies("llvm=spack")
        ):
            env.set("CHPL_TARGET_COMPILER", "llvm")
        else:
            env.set("CHPL_TARGET_COMPILER", self.compiler_map[self.spec.compiler.name])

        # Undo spack compiler wrappers:
        # the C/C++ compilers must work post-install
        # If we ever switch back to using llvm-amdgpu for some ROCm versions,
        # we will need a separate case here to use the binaries it provides
        # rather than those of vanilla LLVM.
        if self.spec.satisfies("llvm=spack"):
            env.set("CHPL_LLVM_CONFIG", join_path(self.spec["llvm"].prefix, "bin", "llvm-config"))
            real_cc = join_path(self.spec["llvm"].prefix, "bin", "clang")
            real_cxx = join_path(self.spec["llvm"].prefix, "bin", "clang++")
        else:
            real_cc = self.compiler.cc
            real_cxx = self.compiler.cxx

        if self.spec.satisfies("llvm=spack") or self.spec.satisfies("llvm=none"):
            env.set("CHPL_TARGET_CC", real_cc)
            env.set("CHPL_TARGET_CXX", real_cxx)

    def setup_chpl_comm(self, env, spec):
        env.set("CHPL_COMM", spec.variants["comm"].value)

        if self.spec.satisfies("+pshm"):
            env.set("CHPL_GASNET_MORE_CFG_OPTIONS", "--enable-pshm")

    @run_before("configure", when="gasnet=spack")
    def setup_gasnet(self):
        dst = join_path(self.stage.source_path, "third-party", "gasnet", "gasnet-src")
        remove_directory_contents(dst)
        os.rmdir(dst)
        symlink(self.spec["gasnet"].prefix.src, dst)

    def setup_if_not_unset(self, env, var, value):
        if value != "unset" and var in self.chpl_env_vars:
            if value == "spack":
                value = "system"
            env.set(var, value)

    def prepend_cpath_include(self, env, prefix):
        if not is_system_path(prefix):
            env.prepend_path("CPATH", prefix.include)

    def update_lib_path(self, env, prefix):
        if not is_system_path(prefix):
            env.prepend_path("LD_LIBRARY_PATH", prefix.lib)
            env.prepend_path("LIBRARY_PATH", prefix.lib)
            if prefix.lib.pkgconfig is not None:
                env.prepend_path("PKG_CONFIG_PATH", prefix.lib.pkgconfig)

    def setup_env_vars(self, env):
        # variants that appear unused by Spack typically correspond directly to
        # a CHPL_<variant> variable which will be used by the Chapel build system
        for v in self.spec.variants.keys():
            self.setup_if_not_unset(env, "CHPL_" + v.upper(), str(self.spec.variants[v].value))
        self.setup_chpl_compilers(env)
        self.setup_chpl_platform(env)

        # Ensure that Chapel consistently uses the GNU Make selected by Spack
        env.set("CHPL_MAKE", self.spec["gmake"].prefix.bin.make)

        # TODO: a function to set defaults for things where we removed variants
        # We'll set to GPU later if +rocm or +cuda requested
        env.set("CHPL_LOCALE_MODEL", "flat")

        if self.spec.satisfies("+developer"):
            env.set("CHPL_DEVELOPER", "true")
        else:
            # CHPL_DEVELOPER needs to be unset, the value "False" is mishandled
            env.unset("CHPL_DEVELOPER")

        if not self.spec.satisfies("llvm=none"):
            # workaround Spack issue #44746:
            # Chapel does not directly utilize lua, but many of its
            # launchers depend on system installs of batch schedulers
            # (notably Slurm on Cray EX) which depend on a system Lua.
            # LLVM includes lua as a dependency, but a barebones lua
            # install lacks many packages provided by a system Lua,
            # which are often required by system services like Slurm.
            # Disable the incomplete Spack lua package directory to
            # allow the system one to function.
            env.unset("LUA_PATH")
            env.unset("LUA_CPATH")

        if self.spec.variants["gmp"].value == "spack":
            # TODO: why must we add to CPATH to find gmp.h
            # TODO: why must we add to LIBRARY_PATH to find lgmp
            self.prepend_cpath_include(env, self.spec["gmp"].prefix)
            self.update_lib_path(env, self.spec["gmp"].prefix)

        if self.spec.variants["hwloc"].value == "spack":
            self.update_lib_path(env, self.spec["hwloc"].prefix)
            # Need hwloc opt deps for test env, where it does not appear automatic:
            for dep in ["libpciaccess", "libxml2"]:
                if dep in self.spec:
                    self.update_lib_path(env, self.spec[dep].prefix)

        # TODO: unwind builds but resulting binaries fail to run, producing linker errors
        if self.spec.variants["unwind"].value == "spack":
            # chapel package would not build without cpath, missing libunwind.h
            self.prepend_cpath_include(env, self.spec["libunwind"].prefix)
            env.prepend_path("LD_LIBRARY_PATH", self.spec["libunwind"].prefix.lib)

        if self.spec.satisfies("+yaml"):
            self.prepend_cpath_include(env, self.spec["libyaml"].prefix)
            # could not compile test/library/packages/Yaml/writeAndParse.chpl without this
            self.update_lib_path(env, self.spec["libyaml"].prefix)

        if self.spec.satisfies("+zmq"):
            self.prepend_cpath_include(env, self.spec["libzmq"].prefix)
            # could not compile test/library/packages/ZMQ/hello.chpl without this
            self.update_lib_path(env, self.spec["libzmq"].prefix)
            env.prepend_path("PKG_CONFIG_PATH", self.spec["libsodium"].prefix.lib.pkgconfig)

        if self.spec.satisfies("+curl"):
            self.prepend_cpath_include(env, self.spec["curl"].prefix)
            # could not compile test/library/packages/Curl/check-http.chpl without this
            self.update_lib_path(env, self.spec["curl"].prefix)

        if self.spec.satisfies("+cuda"):
            # TODO: why must we add to LD_LIBRARY_PATH to find libcudart?
            env.prepend_path("LD_LIBRARY_PATH", self.spec["cuda"].prefix.lib64)
            env.set("CHPL_CUDA_PATH", self.spec["cuda"].prefix)
            env.set("CHPL_LOCALE_MODEL", "gpu")
            env.set("CHPL_GPU", "nvidia")

        if self.spec.satisfies("+rocm"):
            env.set("CHPL_LOCALE_MODEL", "gpu")
            env.set("CHPL_GPU", "amd")
            env.set("CHPL_GPU_ARCH", self.spec.variants["amdgpu_target"].value[0])
            self.prepend_cpath_include(env, self.spec["hip"].prefix)
            env.set("CHPL_ROCM_PATH", self.spec["hip"].prefix)
            self.update_lib_path(env, self.spec["hip"].prefix)
            self.update_lib_path(env, self.spec["hsa-rocr-dev"].prefix)
        self.setup_chpl_comm(env, self.spec)

    def setup_build_environment(self, env: EnvironmentModifications) -> None:
        self.unset_chpl_env_vars(env)
        self.setup_env_vars(env)
        # Use CC and CXX, so that re-running cmake keeps its cache
        env.set("CHPL_CMAKE_USE_CC_CXX", "1")

    @run_before("configure")
    def print_configuration(self):
        # print all the explicitly set CHPL_* config variables to assist in debugging
        for var in self.chpl_env_vars:
            tty.info(var + "=" + os.getenv(var, "<unset>"))

    def setup_run_environment(self, env: EnvironmentModifications) -> None:
        self.setup_env_vars(env)
        chpl_home = join_path(self.prefix.share, "chapel", self._output_version_short)
        env.prepend_path("PATH", join_path(chpl_home, "util"))
        env.set(
            "CHPL_MAKE_THIRD_PARTY",
            join_path(self.prefix.lib, "chapel", self._output_version_short),
        )
        with when("@2.2:2.5"):
            env.set("CHPL_HOME", chpl_home)

    def get_chpl_version_from_cmakelists(self) -> str:
        cmake_lists = None
        if os.path.exists(join_path(self.prefix.share, "chapel", "CMakeLists.txt")):
            cmake_lists = join_path(self.prefix.share, "chapel", "CMakeLists.txt")
        else:
            cmake_lists = join_path(self.build_directory, "CMakeLists.txt")
        assert cmake_lists is not None and os.path.exists(cmake_lists)
        with open(cmake_lists, "r") as f:
            # read CMakeLists.txt to get the CHPL_MAJOR_VERSION and CHPL_MINOR_VERSION
            # and then construct the path from that
            chpl_major_version = None
            chpl_minor_version = None
            chpl_patch_version = None
            for line in f:
                if "set(CHPL_MAJOR_VERSION" in line:
                    chpl_major_version = line.split()[1].strip(")")
                if "set(CHPL_MINOR_VERSION" in line:
                    chpl_minor_version = line.split()[1].strip(")")
                if "set(CHPL_PATCH_VERSION" in line:
                    chpl_patch_version = line.split()[1].strip(")")
                if (
                    chpl_major_version is not None
                    and chpl_minor_version is not None
                    and chpl_patch_version is not None
                ):
                    break
        assert (
            chpl_major_version is not None
            and chpl_minor_version is not None
            and chpl_patch_version is not None
        )
        chpl_version_string = "{}.{}.{}".format(
            chpl_major_version, chpl_minor_version, chpl_patch_version
        )
        return chpl_version_string

    def is_versioned_release(self) -> bool:
        # detect main or possibly other branch names
        matches = re.findall(r"[^0-9.]", str(self.spec.version))
        return len(matches) == 0

    @property
    @memoized
    def _output_version_long(self) -> str:
        if not self.is_versioned_release():
            return self.get_chpl_version_from_cmakelists()
        spec_vers_str = str(self.spec.version.up_to(3))
        return spec_vers_str

    @property
    @memoized
    def _output_version_short(self) -> str:
        if not self.is_versioned_release():
            return ".".join(self.get_chpl_version_from_cmakelists().split(".")[:-1])
        spec_vers_str = str(self.spec.version.up_to(2))
        return spec_vers_str

    def test_version(self):
        """Perform version checks on selected installed package binaries."""
        expected = f"version {self._output_version_long}"
        exes = ["chpl"]

        if self.spec.satisfies("+chpldoc"):
            exes.append("chpldoc")

        for exe in exes:
            reason = f"ensure version of {exe} is {self._output_version_long}"
            with test_part(self, f"test_version_{exe}", purpose=reason):
                path = join_path(self.prefix.bin, exe)
                if not os.path.isfile(path):
                    raise SkipTest(f"{path} is not installed")
                prog = which(path, required=True)
                output = prog("--version", output=str.split, error=str.split)
                assert expected in output

    def check(self):
        # TODO: we skip the self-check because it's ran by default but:
        #       - make check doesn't work at build time b/c the PATH isn't yet updated
        #       - make test is a long running operation
        pass

    def check_chpl_install_gasnet(self):
        """Setup env to run self-test after installing the package with gasnet"""
        with set_env(
            GASNET_SPAWNFN="L",
            GASNET_QUIET="yes",
            GASNET_ROUTE_OUTPUT="0",
            QT_AFFINITY="no",
            CHPL_QTHREAD_ENABLE_OVERSUBSCRIPTION="1",
            CHPL_RT_MASTERIP="127.0.0.1",
            CHPL_RT_WORKERIP="127.0.0.0",
            CHPL_LAUNCHER="",
        ):
            return subprocess.run(["util/test/checkChplInstall"])

    def check_chpl_install(self):
        if self.spec.variants["comm"].value != "none":
            return self.check_chpl_install_gasnet()
        else:
            return subprocess.run(["util/test/checkChplInstall"])

    def test_hello(self):
        """Run the hello world test"""
        with working_dir(self.test_suite.current_test_cache_dir):
            with set_env(CHPL_CHECK_HOME=self.test_suite.current_test_cache_dir):
                with test_part(self, "test_hello_checkChplInstall", purpose="test hello world"):
                    if self.spec.satisfies("+cuda") or self.spec.satisfies("+rocm"):
                        with set_env(COMP_FLAGS="--no-checks --no-compiler-driver"):
                            res = self.check_chpl_install()
                            assert res and res.returncode == 0
                    else:
                        res = self.check_chpl_install()
                        assert res and res.returncode == 0

    # TODO: This is a pain because the checkChplDoc script doesn't have the same
    # support for CHPL_CHECK_HOME and chpldoc is finicky about CHPL_HOME
    def test_chpldoc(self):
        """Run the chpldoc test"""
        if not self.spec.satisfies("+chpldoc"):
            print("Skipping chpldoc test as chpldoc variant is not set")
            return
        else:
            # TODO: Need to update checkChplDoc to work in the spack testing environment
            pass

    @run_after("install")
    def copy_test_files(self):
        """Copy test files to the install directory"""
        test_files = [
            "examples/",
            "util/start_test",
            "util/test",
            "util/chplenv",
            "util/config",
            "util/printchplenv",
            "chplconfig",
            "make",
            "third-party/chpl-venv/",
        ]
        cache_extra_test_sources(self, test_files)
