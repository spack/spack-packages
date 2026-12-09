# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

import os
import re

from spack_repo.builtin.build_systems.generic import Package

from spack.package import *


class Bazel(Package):
    """Bazel is an open-source build and test tool similar to Make, Maven, and
    Gradle. It uses a human-readable, high-level build language. Bazel supports
    projects in multiple languages and builds outputs for multiple platforms.
    Bazel supports large codebases across multiple repositories, and large
    numbers of users."""

    homepage = "https://bazel.build/"
    url = "https://github.com/bazelbuild/bazel/releases/download/3.1.0/bazel-3.1.0-dist.zip"

    maintainers("LydDeb")

    tags = ["build-tools"]

    license("Apache-2.0")

    version("9.3.2", sha256="53a1cc021ac515b667ab8bf2114b50184fbfc492cd35ff4584b40617a64c7413")
    version("9.3.0", sha256="2574404ada2d6dbbda58b02aa88b17c479763790e18cb875078c40c849cf6710")
    version("8.8.0", sha256="71cea4e6df77d5d85e185db7f238d96db50132bf40c94e4978a35d92eaf42108")
    version("7.7.1", sha256="6181b3570c2f657d989b1141fb0c1a08eb5f08106ca577dc7dc52e7d0238379a")
    version("7.7.0", sha256="277946818c77fff70be442864cecc41faac862b6f2d0d37033e2da0b1fee7e0f")
    version("7.6.2", sha256="320582db87133c6a7b58d93b6a97bb7d67916fe7940d60fbb4ecc36c7a48da6d")
    version("7.4.1", sha256="83386618bc489f4da36266ef2620ec64a526c686cf07041332caff7c953afaf5")
    version("7.0.2", sha256="dea2b90575d43ef3e41c402f64c2481844ecbf0b40f8548b75a204a4d504e035")
    version("7.0.1", sha256="596b13e071d27c43343ec8f5d263cb5312fafe7ef8702401f7ed492f182f4e6c")
    version("7.0.0", sha256="477e54f6374001f439a9471ba1de9d7824daf129db95510849ecc5e19ce88170")
    version("6.5.0", sha256="fc89da919415289f29e4ff18a5e01270ece9a6fe83cb60967218bac4a3bb3ed2")
    version("6.4.0", sha256="bd88ff602c8bbb29ee82ba2a6b12ad092d51ec668c6577f9628f18e48ff4e51e")
    version("6.3.2", sha256="8cd7feac58193be2bcba451ba6688a46824d37ca6359ff58e0d44eb98f042948")
    version("6.3.1", sha256="2676319e86c5aeab142dccd42434364a33aa330a091c13562b7de87a10e68775")
    version("6.3.0", sha256="902198981b1d26112fc05913e79f1b3e9772c3f95594caf85619d041ba06ede0")
    version("6.2.1", sha256="4cf4d264bff388ee0012735728630d23832d3c9d021383b2fadceadb0775dd6b")
    version("6.2.0", sha256="f1e8f788637ac574d471d619d2096baaca04a19b57a034399e079633db441945")
    version("6.1.2", sha256="6fb3ee22fe9fa86d82e173572d504c089f10825d749725592626e090b38c9679")
    version("6.1.1", sha256="6b900f26d676c7eca1d2e7dff9b71890dabd3ff59cab2a2d2178bc8a0395342a")
    version("6.1.0", sha256="c4b85675541cf66ee7cb71514097fdd6c5fc0e02527243617a4f20ca6b4f2932")
    version("6.0.0", sha256="7bc0c5145c19a56d82a08fce6908c5e1a0e75e4fbfb3b6f12b4deae7f4b38cbc")
    version("5.4.0", sha256="a1c62d9bcb4e03106ddf0b7bd96196ba246e1c9b7a935daf8d9beda8bbdcb8a1")
    version("5.3.2", sha256="3880ad919592d1e3e40c506f13b32cd0a2e26f129d87cb6ba170f1801d7d7b82")
    version("4.2.4", sha256="d5ba2ef28da5275f22e832aaa7f9319c61ea5db9b6a3e23b28a6a64ad03078f3")
    version("4.2.3", sha256="b0e84d0538f3ec2b95a49bae31a5066f0967281a3ca99965016fbe178acd2d3d")
    with default_args(deprecated=True):
        # https://github.com/bazelbuild/bazel/security/advisories/GHSA-mxr8-q875-rhwq
        version("5.3.1", sha256="18486e7152ca26b26585e9b2a6f49f332b116310d3b7e5b70583f1f1f24bb8ae")
        version("5.3.0", sha256="ee801491ff0ec3a562422322a033c9afe8809b64199e4a94c7433d4e14e6b921")
        version("5.2.0", sha256="820a94dbb14071ed6d8c266cf0c080ecb265a5eea65307579489c4662c2d582a")
        version("5.1.1", sha256="7f5d3bc1d344692b2400f3765fd4b5c0b636eb4e7a8a7b17923095c7b56a4f78")
        version("5.1.0", sha256="4de301f509fc6d0cbc697b2017384ecdc94df8f36245bbcbedc7ea6780acc9f5")
        version("5.0.0", sha256="072dd62d237dbc11e0bac02e118d8c2db4d0ba3ba09f1a0eb1e2a460fb8419db")
        version("4.2.2", sha256="9981d0d53a356c4e87962847750a97c9e8054e460854748006c80f0d7e2b2d33")
        version("4.2.1", sha256="12ea7aa11e2bdb12de1dceb9939a22e96f5a480437cb17c123379d8e0fdf5e82")
        version("4.2.0", sha256="74814b63920aaee47dbbbee7082e5c4317e4eebaf07e03c5fb5626e1716f1034")
        version("4.1.0", sha256="f377d755c96a50f6bd2f423562598d822f43356783330a0b780ad442864d6eeb")
        version("4.0.0", sha256="d350f80e70654932db252db380d2ec0144a00e86f8d9f2b4c799ffdb48e9cdd1")
        version("3.7.2", sha256="de255bb42163a915312df9f4b86e5b874b46d9e8d4b72604b5123c3a845ed9b1")

    variant(
        "nodepfail",
        default=True,
        description="Disable failing dependency checks due to injected absolute paths - "
        "required for most builds using bazel with spack",
    )

    # https://github.com/bazelbuild/bazel/blob/master/docs/install/compile-source.mdx
    depends_on("bash", type=("build", "run"))
    depends_on("zip", when="platform=linux", type=("build", "run"))
    depends_on("unzip", when="platform=linux", type=("build", "run"))

    # Tools that shell actions may run without declaring them
    with default_args(type=("build", "run")):
        depends_on("coreutils")
        depends_on("diffutils")
        depends_on("file")
        depends_on("findutils")
        depends_on("gawk")
        depends_on("grep")
        depends_on("gzip")
        depends_on("patch")
        depends_on("sed")
        depends_on("tar")
        depends_on("which")
    depends_on("c", type="build")
    depends_on("cxx", type="build")
    depends_on("java@25", when="@10:", type=("build", "run"))
    depends_on("java@21", when="@7.2:9", type=("build", "run"))
    depends_on("java@11", when="@5.3:7.1", type=("build", "run"))
    depends_on("java@8,11", when="@:5.2", type=("build", "run"))
    depends_on("python+pythoncmd", type=("build", "run"))

    # https://github.com/bazelbuild/bazel/pull/27014
    # https://github.com/bazelbuild/bazel/pull/27160
    conflicts("os=tahoe", when="@:7.6.1,8:8.4.1")

    patch(
        "https://github.com/bazelbuild/bazel/commit/05b1f061c9256ec0eb6fb71716ed93feb0c31b59.patch?full_index=1",
        sha256="e695708d20fbb84d94e1d2a896330de6222f9f20bb34ef65cdfe634d3454f06c",
        when="@7.0",
    )

    # Pass Spack environment variables to the build
    patch("bazelruleclassprovider-0.25.patch")

    # Inject include paths
    patch("unix_cc_configure-3.0.patch", when="@:7")

    # Set CC and CXX
    patch("compile-0.29.patch")

    # Disable dependency search
    patch("cppcompileaction-7.4.1.patch", when="@7.4: +nodepfail")
    patch("cppcompileaction-7.0.0.patch", when="@7.0 +nodepfail")
    patch("cppcompileaction-0.3.2.patch", when="@:6 +nodepfail")

    # https://github.com/bazelbuild/bazel/issues/17956
    patch("apple-clang-14.0.3.patch", when="@:4.2.3,5:6.1.1")

    # https://github.com/bazelbuild/bazel/issues/17958
    patch(
        "https://github.com/bazelbuild/bazel/commit/43dadb275b3f9690242bf2d94a0757c721d231a9.patch?full_index=1",
        sha256="af73a49006baa05475b1b79dad83e1e014ebfe22f38aa55774f9a465404aed54",
        when="@5.0:5.4.0,6.0",
    )

    # Fix build with Fujitsu compiler
    patch("blaze_util_posix-0.29.1.patch", when="%fj")
    patch("unix_cc_configure_fj-5.2.patch", when="@5.2:%fj")
    patch("unix_cc_configure_fj-5.0.patch", when="@5.0:5.1%fj")
    patch("unix_cc_configure_fj-0.29.1.patch", when="@:4%fj")
    patch("bazelruleclassprovider_fj-0.25.patch", when="%fj")

    # https://github.com/bazelbuild/bazel/pull/27014
    # https://github.com/bazelbuild/bazel/pull/27160
    conflicts("os=tahoe", when="@:7.6,8:8.4.1")

    # https://blog.bazel.build/2021/05/21/bazel-4-1.html
    conflicts("platform=darwin target=aarch64:", when="@:4.0")

    # https://github.com/bazelbuild/bazel/issues/18642
    patch(
        "https://github.com/bazelbuild/bazel/commit/fe9754f0c14e15bd02fb231995cba473278d853b.patch?full_index=1",
        sha256="c2dd258f11786b32f75d91013a3ebd3d0876be2628acadb2ac8331e06fd2e657",
        when="@6.0:6.4",
    )
    conflicts("%gcc@13:", when="@:5")

    # Patches for compiling various older bazels which had ICWYU violations revealed by
    # (but not unique to) GCC 11 header changes. These are derived from
    # https://gitlab.alpinelinux.org/alpine/aports/-/merge_requests/29084/
    patch("gcc11_1.patch", when="@:4 %gcc@11:")
    patch("gcc11_2.patch", when="@:4 %gcc@11:")
    patch("gcc11_3.patch", when="@:4 %gcc@11:")
    patch("gcc11_4.patch", when="@4.1:4 %gcc@11:")

    # https://github.com/bazelbuild/bazel/pull/27001
    patch("missing-headers-gcc15.patch", when="@:7.6 %gcc@15:")

    # Bazel-4.0.0 does not compile with gcc-11
    # Newer versions of grpc and abseil dependencies are needed but are not in bazel-4.0.0
    conflicts("@4.0.0", when="%gcc@11:")

    # https://github.com/bazelbuild/bazel/pull/23667
    patch(
        "https://github.com/bazelbuild/bazel/commit/4a32d7b98423682be9c47f571afbfbb587605895.patch?full_index=1",
        sha256="18152e63b1d07aca11c126656175ceab92d4937bade13477f93322efdaf0fca1",
        when="@7.1:7.3",
    )
    patch("01_remove_werror_7.patch", when="@7.0")
    conflicts("%apple-clang@16:", when="@:6")

    executables = ["^bazel$"]

    # Download resources to perform offline build with bazel.
    # The following URLs and sha256 are in the file distdir_deps.bzl at the root of bazel sources.
    resource_dictionary = {}
    resource_dictionary["bazel_skylib"] = {
        "url": "https://github.com/bazelbuild/bazel-skylib/releases/download/1.0.1/bazel-skylib-1.0.1.tar.gz",
        "sha256": "f1c8360c01fcf276778d3519394805dc2a71a64274a3a0908bc9edff7b5aebc8",
        "when": "@4:6",
    }
    resource_dictionary["com_google_absl"] = {
        "url": "https://github.com/abseil/abseil-cpp/archive/refs/tags/20230802.0.tar.gz",
        "sha256": "59d2976af9d6ecf001a81a35749a6e551a335b949d34918cfade07737b9d93c5",
        "when": "@6.0:6.4",
    }
    resource_dictionary["zulu_11_56_19"] = {
        "url": "https://mirror.bazel.build/cdn.azul.com/zulu/bin/zulu11.56.19-ca-jdk11.0.15-linux_x64.tar.gz",
        "sha256": "e064b61d93304012351242bf0823c6a2e41d9e28add7ea7f05378b7243d34247",
        "when": "@6",
    }
    resource_dictionary["zulu_11_50_19"] = {
        "url": "https://mirror.bazel.build/openjdk/azul-zulu11.50.19-ca-jdk11.0.12/zulu11.50.19-ca-jdk11.0.12-linux_x64.tar.gz",
        "sha256": "b8e8a63b79bc312aa90f3558edbea59e71495ef1a9c340e38900dd28a1c579f3",
        "when": "@5",
    }
    resource_dictionary["zulu_11_37_17"] = {
        "url": "https://mirror.bazel.build/openjdk/azul-zulu11.37.17-ca-jdk11.0.6/zulu11.37.17-ca-jdk11.0.6-linux_x64.tar.gz",
        "sha256": "360626cc19063bc411bfed2914301b908a8f77a7919aaea007a977fa8fb3cde1",
        "when": "@4",
    }
    for resource_name in resource_dictionary.keys():
        resource(
            when=resource_dictionary[resource_name]["when"],
            name=resource_name,
            url=resource_dictionary[resource_name]["url"],
            sha256=resource_dictionary[resource_name]["sha256"],
            destination="archive",
            expand=False,
        )

    @classmethod
    def determine_version(cls, exe):
        output = Executable(exe)("version", output=str, error=str)
        match = re.search(r"Build label: ([\d.]+)", output)
        return match.group(1) if match else None

    def setup_build_environment(self, env: EnvironmentModifications) -> None:
        # fix the broken linking (on power9)
        # https://github.com/bazelbuild/bazel/issues/10327
        env.set("BAZEL_LINKOPTS", "")
        env.set("BAZEL_LINKLIBS", "-lstdc++:-lm")

        env.set("EMBED_LABEL", str(self.version))

        # https://github.com/bazelbuild/bazel/issues/27349
        # https://github.com/bazelbuild/bazel/issues/27401
        if self.spec.satisfies("@7.6.2:7"):
            env.set("BAZEL_DEV_VERSION_OVERRIDE", str(self.version))

        args = ["--color=no", "--verbose_failures", f"--jobs={make_jobs}"]

        # Use local java installation
        if self.spec.satisfies("@6:"):
            args.append("--tool_java_runtime_version=local_jdk")
        else:
            args.append("--host_javabase=@local_jdk//:jdk")

        # Without Xcode.app bazel falls back to -target *-apple-macosx10.11,
        # which the macOS 27 SDK libc++ rejects. Pass the real OS version.
        if self.spec.satisfies("platform=darwin"):
            macos = str(macos_version())
            args.append(f"--macos_minimum_os={macos}")
            args.append(f"--host_macos_minimum_os={macos}")

        # Bazel 9 overrides PATH to sandbox the build, but then can't find Spack-installed zip
        if self.spec.satisfies("@9:"):
            args.extend(["--action_env=PATH", "--host_action_env=PATH"])

        resource_stages = self.stage[1:]
        for _resource in resource_stages:
            try:
                resource_name = _resource.resource.name
                if self.spec.satisfies(self.resource_dictionary[resource_name]["when"]):
                    archive_path = _resource.source_path
                    args.append(f"--distdir={archive_path}")
            except AttributeError:
                continue

        env.set("EXTRA_BAZEL_ARGS", " ".join(args))

    def _write_default_shell(self, path: str) -> None:
        """Write the shell that bazel runs actions with: bash with the default tools on PATH."""
        tools = (
            "coreutils",
            "diffutils",
            "file",
            "findutils",
            "gawk",
            "grep",
            "gzip",
            "patch",
            "python",
            "sed",
            "tar",
            "unzip",
            "which",
            "zip",
        )
        tool_path = ":".join(self.spec[t].prefix.bin for t in tools if t in self.spec)
        mkdirp(os.path.dirname(path))
        with open(path, "w", encoding="utf-8") as f:
            f.write(
                "#!/bin/sh\n"
                f'PATH="${{PATH:+$PATH:}}{tool_path}"\n'
                "export PATH\n"
                f'exec {self.spec["bash"].prefix.bin.bash} "$@"\n'
            )
        set_executable(path)

    @property
    def default_shell(self) -> str:
        return join_path(self.prefix.libexec, "bazel", "bash")

    @run_before("install")
    def bootstrap(self):
        default_shell = join_path(self.stage.path, "default-shell", "bash")
        self._write_default_shell(default_shell)
        bash = which("bash", required=True)
        bash("./compile.sh", extra_env={"BAZEL_SH": default_shell})

    def install(self, spec, prefix):
        mkdir(prefix.bin)
        install("output/bazel", prefix.bin)
        self._write_default_shell(self.default_shell)

    def setup_run_environment(self, env: EnvironmentModifications) -> None:
        # Externals and installations from older recipes do not have the default shell
        if os.path.exists(self.default_shell):
            env.set("BAZEL_SH", self.default_shell)

    def setup_dependent_build_environment(
        self, env: EnvironmentModifications, dependent_spec: Spec
    ) -> None:
        self.setup_run_environment(env)

    @run_after("install")
    @on_package_attributes(run_tests=True)
    def install_test(self):
        # https://github.com/Homebrew/homebrew-core/blob/master/Formula/bazel.rb

        # Bazel does not work properly on NFS, switch to /tmp
        with working_dir("/tmp/spack/bazel/spack-test", create=True):
            touch("WORKSPACE")

            with open("ProjectRunner.java", "w") as f:
                f.write(
                    """\
public class ProjectRunner {
    public static void main(String args[]) {
        System.out.println("Hi!");
    }
}"""
                )

            with open("BUILD", "w") as f:
                f.write(
                    """\
java_binary(
    name = "bazel-test",
    srcs = glob(["*.java"]),
    main_class = "ProjectRunner",
)"""
                )

            # Spack's logs don't handle colored output well
            bazel = Executable(self.command.path)
            bazel(
                "--output_user_root=/tmp/spack/bazel/spack-test",
                "build",
                "--color=no",
                f"--jobs={make_jobs}",
                "//:bazel-test",
            )

            exe = Executable("bazel-bin/bazel-test")
            assert exe(output=str) == "Hi!\n"

    def setup_dependent_package(self, module, dependent_spec):
        module.bazel = Executable(self.command.path)

    @property
    def parallel(self):
        return not self.spec.satisfies("%fj")
