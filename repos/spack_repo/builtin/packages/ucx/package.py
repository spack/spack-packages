# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)
import glob
import os
import re
import shutil

from spack_repo.builtin.build_systems.autotools import AutotoolsPackage
from spack_repo.builtin.build_systems.cuda import CudaPackage
from spack_repo.builtin.build_systems.hpcx import hpcx_component_dir, hpcx_root

from spack.package import *


class Ucx(AutotoolsPackage, CudaPackage):
    """a communication library implementing high-performance messaging for
    MPI/PGAS frameworks"""

    homepage = "https://www.openucx.org"
    url = "https://github.com/openucx/ucx/releases/download/v1.3.1/ucx-1.3.1.tar.gz"
    git = "https://github.com/openucx/ucx.git"

    maintainers("hppritcha")
    tags = ["hpcx"]

    license("BSD-3-Clause")

    executables = ["^ucx_info$"]

    version("master", branch="master", submodules=True)

    # Current
    version("1.23.0", sha256="a4e354935de55083a7c52a81ee245bd439af96d216362dbf9c996970fc2230ce")

    # Still supported
    version("1.22.0", sha256="258941cddd14ca60d38c0d31b9b09ec1052c901086841011a498da8b55a3cb24")
    version("1.21.1", sha256="54f0d5471b0bbee28bb1dc10f72023d155026cefa2edcb8a36a282cfb26e93bd")
    version("1.21.0", sha256="2374d2fcf3186fbfd5e27633ab153aabaeb6b4f503a88563d2aca67cf51ed2c1")
    version("1.20.1", sha256="545c419a7b5e04643cb8bff5a19b3b5071a8f8f0605f1e8efb36f8f3d7bfb9d3")
    version("1.20.0", sha256="7c8a6093cada179aa1d851b83625e3b25ed5658966e309de5118c27a038c7ef9")
    version("1.19.1", sha256="dea5d821fce05b6ffe175a74e6e148386dd85791409fc71242f3d1369100fd8a")
    version("1.19.0", sha256="9af07d55281059542f20c5b411db668643543174e51ac71f53f7ac839164f285")
    version("1.18.1", sha256="8018dd75f11b5e8d6e57dcdb5b798d2c1f000982c353efde1f3170025c6c3b4c")
    version("1.18.0", sha256="fa75070f5fa7442731b4ef5fc9549391e147ed3d859afeb1dad2d4513b39dc33")
    version("1.17.0", sha256="34658e282f99f89ce7a991c542e9727552734ac6ad408c52f22b4c2653b04276")
    version("1.16.0", sha256="f73770d3b583c91aba5fb07557e655ead0786e057018bfe42f0ebe8716e9d28c")
    version("1.15.0", sha256="4b202087076bc1c98f9249144f0c277a8ea88ad4ca6f404f94baa9cb3aebda6d")
    version("1.14.1", sha256="baa0634cafb269a3112f626eb226bcd2ca8c9fcf0fec3b8e2a3553baad5f77aa")
    version("1.14.0", sha256="9bd95e2059de5dece9dddd049aacfca3d21bfca025748a6a0b1be4486e28afdd")
    version("1.13.1", sha256="efc37829b68e131d2acc82a3fd4334bfd611156a756837ffeb650ab9a9dd3828")
    version("1.13.0", sha256="8a3881f21fe2788113789f5bae1c8174e931f7542de0a934322a96ef354e5e3d")

    # Retired
    version("1.12.1", sha256="40b447c8e7da94a253f2828001b2d76021eb4ad39647107d433d62d61e18ae8e")
    version("1.12.0", sha256="93e994de2d1a4df32381ea92ba4c98a249010d1720eb0f6110dc72c9a7d25db6")
    version("1.11.2", sha256="deebf86a5344fc2bd9e55449f88c650c4514928592807c9bc6fe4190e516c6df")
    version("1.11.1", sha256="29338cad18858517f96b46ff83bdd259a5899e274792cebd269717c660aa86fd")
    version("1.11.0", sha256="b7189b69fe0e16e3c03784ef674e45687a9c520750bd74a45125c460ede37647")
    version("1.10.1", sha256="ae9a108af6842ca135e7ec9b6131469adf9f1e50f899349fafcc69a215368bc9")
    version("1.10.0", sha256="b885e24b1b94724c03cb213c355381e98df1e2d1fd7f633cf8055b6dd05db92d")
    version("1.9-dev", branch="v1.9.x")
    version("1.9.0", sha256="a7a2c8841dc0d5444088a4373dc9b9cc68dbffcd917c1eba92ca8ed8e5e635fb")
    version("1.8.1", sha256="a48820cb8d0761b5ccf3e7ba03a7c8c1dde6276017657178829e07ffc35b556a")
    version("1.8.0", sha256="e400f7aa5354971c8f5ac6b881dc2846143851df868088c37d432c076445628d")
    version("1.7.0", sha256="6ab81ee187bfd554fe7e549da93a11bfac420df87d99ee61ffab7bb19bdd3371")
    version("1.6.1", sha256="1425648aa03f5fa40e4bc5c4a5a83fe0292e2fe44f6054352fbebbf6d8f342a1")
    version("1.6.0", sha256="360e885dd7f706a19b673035a3477397d100a02eb618371697c7f3ee4e143e2c")
    version("1.5.2", sha256="1a333853069860e86ba69b8d071ccc9871209603790e2b673ec61f8086913fad")
    version("1.5.1", sha256="567119cd80ad2ae6968ecaa4bd1d2a80afadd037ccc988740f668de10d2fdb7e")
    version("1.5.0", sha256="84f6e4fa5740afebb9b1c8bb405c07206e58c56f83120dcfcd8dc89e4b7d7458")
    version("1.4.0", sha256="99891a98476bcadc6ac4ef9c9f083bc6ffb188a96b3c3bc89c8bbca64de2c76e")
    version("1.3.1", sha256="e058c8ec830d2f50d9db1e3aaaee105cd2ad6c1e6df20ae58b9b4179de7a8992")
    version("1.3.0", sha256="71e69e6d78a4950cc5a1edcbe59bf7a8f8e38d59c9f823109853927c4d442952")
    version("1.2.2", sha256="914d10fee8f970d4fb286079dd656cf8a260ec7d724d5f751b3109ed32a6da63")
    version("1.2.1", sha256="fc63760601c03ff60a2531ec3c6637e98f5b743576eb410f245839c84a0ad617")
    version("1.2.0", sha256="1e1a62d6d0f89ce59e384b0b5b30b416b8fd8d7cedec4182a5319d0dfddf649c")

    simd_values = ("avx", "sse41", "sse42")

    variant("assertions", default=False, description="Enable assertions")
    variant(
        "backtrace_detail",
        default=False,
        description="Enable using BFD support "
        "for detailed backtrace. Note: this adds a dependency on binutils, you may "
        "want to mark binutils as external or depend on binutils~ld to avoid "
        "changing the linker during the build of ucx.",
    )
    variant("debug", default=False, description="Enable debugging")
    variant("examples", default=True, description="Keep examples")
    variant("java", default=False, description="Builds with Java bindings")
    variant(
        "libs",
        default="shared,static",
        values=("shared", "static"),
        multi=True,
        description="Build shared libs, static libs or both",
    )
    variant("logging", default=False, description="Enable logging")
    variant("stats", default=False, description="Enable statistics counters (UCS_STATS)")
    variant("numa", default=True, when="@:1.14", description="Enable NUMA support")
    variant("openmp", default=True, description="Use OpenMP")
    variant(
        "opt",
        default="3",
        values=("0", "1", "2", "3"),
        multi=False,
        description="Set optimization level",
    )
    variant("optimizations", default=True, description="Enable optimizations")
    variant("parameter_checking", default=False, description="Enable parameter checking")
    variant("pic", default=True, description="Builds with PIC support")
    variant("rocm", default=False, description="Enable ROCm support")
    variant(
        "simd",
        description="SIMD features",
        values=disjoint_sets(("auto",), simd_values)
        .with_default("auto")
        .with_non_feature_values("auto"),
    )
    variant("thread_multiple", default=False, description="Enable thread support in UCP and UCT")
    variant(
        "ucg",
        default=False,
        description="Enable the group collective operations (experimental component)",
    )
    variant("vfs", default=False, when="@1.11.0:", description="UCX Virtual Filesystem support")

    variant(
        "cm",
        default=False,
        when="@:1.10",
        description="Compile with IB Connection Manager support",
    )
    variant("cma", default=False, description="Enable Cross Memory Attach")
    variant("dc", default=False, description="Compile with IB Dynamic Connection support")
    variant("dm", default=False, description="Compile with Device Memory support")
    variant("gdrcopy", default=False, description="Enable gdrcopy support")
    variant("ib_hw_tm", default=False, description="Compile with IB Tag Matching support")
    variant("knem", default=False, description="Enable KNEM support")
    variant("mlx5_dv", default=False, description="Compile with mlx5 Direct Verbs support")
    variant("rc", default=False, description="Compile with IB Reliable Connection support")
    variant("rdmacm", default=False, description="Enable the use of RDMACM")
    variant("ud", default=False, description="Compile with IB Unreliable Datagram support")
    variant("verbs", default=False, description="Build OpenFabrics support")
    variant("xpmem", default=False, description="Enable XPMEM support")
    variant("gtest", default=False, description="Build and install Googletest")
    variant("ze", default=False, description="Enable Intel GPU support")

    depends_on("c", type="build")  # generated
    depends_on("cxx", type="build")  # generated
    depends_on("findutils", type="build")

    depends_on("binutils+ld", when="%aocc", type="build")
    depends_on("binutils", when="+backtrace_detail")
    depends_on("gdrcopy", when="@1.7:+gdrcopy")
    depends_on("gdrcopy@1.3", when="@:1.6+gdrcopy")
    depends_on("java@8", when="+java")
    depends_on("knem", when="+knem")
    depends_on("libfuse@3:", when="+vfs")
    depends_on("maven", when="+java")
    depends_on("numactl", when="+numa")
    depends_on("pkgconfig", type="build")
    depends_on("rdma-core", when="+rdmacm")
    depends_on("rdma-core", when="+verbs")
    depends_on("xpmem", when="+xpmem")
    depends_on("hip", when="+rocm")
    depends_on("hsa-rocr-dev", when="+rocm")

    conflicts("+gdrcopy", when="~cuda", msg="gdrcopy currently requires cuda support")
    conflicts("+rocm", when="+gdrcopy", msg="gdrcopy > 2.0 does not support rocm")

    # https://github.com/openucx/ucx/issues/10589
    conflicts("%gcc@15:", when="@:1.18")

    # External detection is driven by the build configuration that "ucx_info -b"
    # reports (i.e. the installed config.h), not by the configure line from
    # "ucx_info -v".  The configure line is unreliable as a primary source
    # because most UCX components are either on by default (rc, ud, dc, dm,
    # ib_hw_tm, mlx5) or auto-detected (rdmacm, knem, xpmem, bfd, fuse3, cuda,
    # rocm), so they never show up there unless a packager explicitly overrode
    # them.  Parsing only the configure line badly under-detects vendor builds
    # such as HPCX, MOFED and distro packages.

    #: Variants detected from a single "#define <name> 1" in "ucx_info -b".
    detection_defines = {
        "assertions": "ENABLE_ASSERT",
        "backtrace_detail": "HAVE_DETAILED_BACKTRACE",
        "dc": "HAVE_TL_DC",
        "debug": "ENABLE_DEBUG_DATA",
        "dm": "HAVE_IBV_DM",
        "ib_hw_tm": "IBV_HW_TM",
        "parameter_checking": "ENABLE_PARAMS_CHECK",
        "rc": "HAVE_TL_RC",
        "thread_multiple": "ENABLE_MT",
        "ud": "HAVE_TL_UD",
        "verbs": "HAVE_IB",
    }

    #: Variants detected from the "<component>_MODULES" lists in "ucx_info -b".
    #: A HAVE_* define is not usable for these: it only says the headers were
    #: found at build time, not that the module was built.  A build that has
    #: ROCm headers installed but was configured --without-rocm still reports
    #: "HAVE_HIP 1" while uct_rocm_MODULES stays empty.
    detection_modules = {
        "cma": (("uct_MODULES", "cma"),),
        "cuda": (("uct_MODULES", "cuda"), ("ucm_MODULES", "cuda")),
        "gdrcopy": (("uct_cuda_MODULES", "gdrcopy"),),
        "knem": (("uct_MODULES", "knem"),),
        "rdmacm": (("uct_MODULES", "rdmacm"),),
        "rocm": (("uct_MODULES", "rocm"), ("ucm_MODULES", "rocm")),
        "vfs": (("ucs_MODULES", "fuse"),),
        "xpmem": (("uct_MODULES", "xpmem"),),
    }

    @classmethod
    def _hpcx_root(cls, exe):
        """The root of the NVIDIA HPC-X installation if ``exe`` is the ucx_info of one of its UCX
        (<root>/ucx/bin, <root>/ucx/mt/bin, or <root>/ucx/<name>/bin of a rebuild with
        utils/hpcx_rebuild.sh), else None. Only these get HPC-X specific detection."""
        return hpcx_root(os.path.dirname(exe), "ucx/bin", "ucx/*/bin")

    @classmethod
    def filter_detected_exes(cls, prefix, exes):
        """NVIDIA HPC-X has a single-threaded UCX in <root>/ucx and a multi-threaded one in
        <root>/ucx/mt (and a rebuilt one in <root>/ucx/<name>), and which of them is on PATH
        depends on the init script that was loaded. All are detected, whichever of them was
        found. Nothing changes for other installations."""
        exes = list(exes)
        for exe in list(exes):
            root = cls._hpcx_root(exe)
            if root is None:
                continue
            ucx_dir = join_path(root, "ucx")
            others = [join_path(ucx_dir, "bin", "ucx_info")]
            others += sorted(glob.glob(join_path(ucx_dir, "*", "bin", "ucx_info")))
            for other in others:
                if other not in exes and os.path.isfile(other):
                    exes.append(other)
        return exes

    @classmethod
    def hpcx_spec(cls, root, mpi_prefix=None):
        """Spec of the UCX of the NVIDIA HPC-X installation in ``root`` with its prefix
        ("ucx@1.23.0+thread_multiple" in <root>/ucx/mt), as a dependency of other externals: the
        one that the init script of the Open MPI in ``mpi_prefix`` uses (<root>/<name>.sh of a
        rebuild in <root>/<name>, else hpcx-mt-init.sh), else the multi-threaded one (ucx/mt),
        else the single-threaded one. None if there is no UCX."""
        prefixes = [join_path(root, "ucx", "mt"), join_path(root, "ucx")]
        script_dir = hpcx_component_dir(root, "HPCX_UCX_DIR", mpi_prefix)
        if script_dir:
            prefixes.insert(0, script_dir)
        for prefix in prefixes:
            exe = join_path(prefix, "bin", "ucx_info")
            if not os.path.isfile(exe):
                continue
            version = cls.determine_version(exe)
            if version:
                variants, _ = cls.determine_variants([exe], version)[0]
                threads = (
                    "+thread_multiple" if "+thread_multiple" in variants else "~thread_multiple"
                )
                return Spec.from_detection(f"ucx@{version}{threads}", external_path=prefix)
        return None

    @classmethod
    def determine_version(cls, exe):
        output = Executable(exe)("-v", output=str, error=str)
        match = re.search(r"# Library version:\s+(\S+)", output)
        # Must be a Version, not a str: determine_variants compares it against
        # ver() ranges, which do not accept plain strings.
        return Version(match.group(1)) if match else None

    @classmethod
    def determine_variants(cls, exes, version):
        results = []
        for exe in exes:
            defines = {}
            for line in Executable(exe)("-b", output=str, error=str).splitlines():
                match = re.match(r"#define\s+(\w+)\s+(.*)", line)
                if match:
                    defines[match.group(1)] = match.group(2).strip().strip('"')

            def is_defined(name):
                return defines.get(name, "0") not in ("0", "")

            def has_module(candidates):
                return any(mod in defines.get(key, "").split(":") for key, mod in candidates)

            found = {v: is_defined(d) for v, d in cls.detection_defines.items()}
            found.update({v: has_module(c) for v, c in cls.detection_modules.items()})

            # mlx5 is folded into the ib module before v1.18 and is a module of
            # its own from v1.18 on, so accept either signal.
            found["mlx5_dv"] = is_defined("HAVE_MLX5_DV") or has_module(
                (("uct_ib_MODULES", "mlx5"),)
            )

            # UCX compiles in logging by default; --disable-logging caps the
            # highest compiled-in level at DEBUG instead of TRACE_POLL.
            found["logging"] = "TRACE" in defines.get("UCS_MAX_LOG_LEVEL", "")

            # Java support is only an automake conditional, so it leaves no
            # trace in the build config.  The configure line is all we have.
            cfg = defines.get("UCX_CONFIGURE_FLAGS", "")
            found["java"] = bool(re.search(r"--with-java(?!=no)", cfg))

            # Variants that only exist for a subset of versions.
            if version in ver(":1.10"):
                found["cm"] = is_defined("HAVE_TL_CM")
            if version not in ver("1.11.0:"):
                found.pop("vfs", None)

            variants = " ".join(("+" if on else "~") + name for name, on in sorted(found.items()))
            if cls._hpcx_root(exe) is None:
                results.append(variants)
            else:
                # The two UCX of an HPC-X tree are detected together, so each has its prefix
                prefix = os.path.dirname(os.path.dirname(exe))
                results.append((variants, {"prefix": prefix}))
        return results

    configure_abs_path = "contrib/configure-release"

    # See https://github.com/openucx/ucx/pull/8629, wrong int type
    patch("commit-2523555.patch", when="@1.13.1")

    def patch(self):
        if self.spec.satisfies("+rocm"):
            filter_file("$$with_rocm", "${with_rocm[@]}", "configure", string=True)
            filter_file(
                "-I$with_rocm/include/hip -I$with_rocm/include",
                "$ROCM_CPPFLAGS",
                "configure",
                string=True,
            )
            filter_file(
                "-L$with_rocm/hip/lib -L$with_rocm/lib", "$ROCM_LDFLAGS", "configure", string=True
            )

            if self.spec.satisfies("@:1.15 ^hip@6:"):
                filter_file("HIP_PLATFORM_HCC", "HIP_PLATFORM_AMD", "configure", string=True)

    @when("@master")
    def autoreconf(self, spec, prefix):
        Executable("./autogen.sh")()

    @when("@1.9-dev")
    def autoreconf(self, spec, prefix):
        Executable("./autogen.sh")()

    def configure_args(self):
        spec = self.spec
        args = ["--without-go", "--disable-doxygen-doc"]  # todo  # todo

        args += self.enable_or_disable("numa")
        args += self.enable_or_disable("assertions")
        args.append("--enable-compiler-opt=" + self.spec.variants["opt"].value)
        args += self.with_or_without("java", activation_value="prefix")
        args += self.enable_or_disable("libs")
        args += self.enable_or_disable("logging")
        args += self.enable_or_disable("stats")
        args += self.enable_or_disable("mt", variant="thread_multiple")
        args += self.with_or_without("openmp")
        args += self.enable_or_disable("optimizations")
        args += self.enable_or_disable("params-check", variant="parameter_checking")
        args += self.enable_or_disable("gtest")
        args += self.with_or_without("pic")

        args += self.with_or_without("cuda", activation_value="prefix")

        args += self.with_or_without("cm")
        args += self.enable_or_disable("cma")
        args += self.with_or_without("dc")
        args += self.with_or_without("dm")
        args += self.with_or_without("gdrcopy", activation_value="prefix")
        args += self.with_or_without("ib-hw-tm", variant="ib_hw_tm")
        args += self.with_or_without("knem", activation_value="prefix")
        args += self.with_or_without("rc")
        args += self.with_or_without("ud")
        args += self.with_or_without("ze")
        args += self.with_or_without("xpmem", activation_value="prefix")

        # mlx5_dv
        # UCX <= 1.17: --with-mlx5-dv
        # UCX >= 1.18: --with-mlx5
        if spec.satisfies("@:1.17"):
            args += self.with_or_without("mlx5-dv", variant="mlx5_dv")
        else:
            args += self.with_or_without("mlx5", variant="mlx5_dv")

        # Virtual filesystem as of UCX 1.11
        if "+vfs" in spec:
            args.append("--with-fuse3=" + self.spec["libfuse"].prefix)
        else:
            args.append("--without-fuse3")

        # Backtraces
        # UCX <= 1.11: --enable-backtrace-detail
        # UCX >= 1.12: --with-bfd
        if "@:1.11" in spec:
            args += self.enable_or_disable("backtrace-detail", variant="backtrace_detail")
        else:
            if "+backtrace_detail" in spec:
                args.append("--with-bfd=" + self.spec["binutils"].prefix)
            else:
                args.append("--without-bfd")

        if "+rdmacm" in spec:
            args.append("--with-rdmacm=" + self.spec["rdma-core"].prefix)
        else:
            args.append("--without-rdmacm")

        if "+verbs" in spec:
            args.append("--with-verbs=" + self.spec["rdma-core"].prefix)
        else:
            args.append("--without-verbs")

        # SIMD flags.
        if self.spec.satisfies("simd=auto"):
            if "avx" in self.spec.target:
                args.append("--with-avx")
            else:
                args.append("--without-avx")
        elif self.spec.satisfies("simd=none"):
            for instr in self.simd_values:
                args.append("--without-" + instr)
        else:
            for instr in self.simd_values:
                if instr in spec.variants["simd"].value:
                    args.append("--with-" + instr)
                else:
                    args.append("--without-" + instr)

        # lld doesn't support '-dynamic-list-data'
        if "%aocc" in spec:
            args.append("LDFLAGS=-fuse-ld=bfd")

        if "+rocm" in spec:
            cppflags = " ".join(
                "-I" + include_dir
                for include_dir in (
                    self.spec["hip"].prefix.include,
                    self.spec["hip"].prefix.include.hip,
                    self.spec["hsa-rocr-dev"].prefix.include.hsa,
                )
            )
            ldflags = " ".join(
                "-L" + library_dir
                for library_dir in (
                    self.spec["hip"].prefix.lib,
                    self.spec["hsa-rocr-dev"].prefix.lib,
                )
            )
            args.extend(["CPPFLAGS=" + cppflags, "LDFLAGS=" + ldflags])
            args.append("--with-rocm=" + self.spec["hip"].prefix)
        else:
            args.append("--without-rocm")

        return args

    @run_after("install")
    def drop_examples(self):
        if self.spec.satisfies("~examples"):
            shutil.rmtree(join_path(self.spec.prefix, "share", "ucx", "examples"))

    @run_after("install")
    def install_gtest(self):
        if self.spec.satisfies("+gtest"):
            install_tree("test", self.spec.prefix.test)
