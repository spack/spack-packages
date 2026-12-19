# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

import re
import subprocess
import sys

from spack_repo.builtin.build_systems.generic import Package

from spack.package import *


class NodeJs(Package):
    """Node.js is an open-source, cross-platform JavaScript runtime environment."""

    homepage = "https://nodejs.org/"
    url = "https://nodejs.org/dist/v13.5.0/node-v13.5.0.tar.gz"
    list_url = "https://nodejs.org/dist/"
    list_depth = 1

    maintainers("cosmicexplorer")

    license("Unicode-TOU")

    # Current (latest features) - odd major number
    with default_args(deprecated=True):
        version(
            "25.9.0", sha256="d55d77187039d4cd85c732f76838f44e3be552054473459dfa9cc0eb611ea664"
        )
        version(
            "25.2.1", sha256="1cbbdb66f99e0c41937eb8763c57e622eab43006742dc4d0856270b17215e376"
        )
    version(
        "23.11.1",
        sha256="75509306732090bfa99b004d097909315f7789badb4a495e82b5f17b6329247a",
        deprecated=True,
    )
    version(
        "21.7.3",
        sha256="ce1f61347671ef219d9c2925313d629d3fef98fc8d7f5ef38dd4656f7d0f58e7",
        deprecated=True,
    )
    version(
        "19.2.0",
        sha256="aac9d1a366fb57d68f4639f9204d1de5d6387656959a97ed929a5ba9e62c033a",
        deprecated=True,
    )
    version(
        "17.9.1",
        sha256="1102f5e0aafaab8014d19c6c57142caf2ba3ef69d88d7a7f0f82798051796027",
        deprecated=True,
    )
    version(
        "15.3.0",
        sha256="cadfa384a5f14591b84ce07a1afe529f28deb0d43366fb0ae4e78afba96bfaf2",
        deprecated=True,
    )

    # LTS (recommended for most users) - even major number
    version("26.15.1", sha256="3808a6e303b9b02b02e559560489b21ea4e893defa0fbe2e99340ca551b928aa")
    version("24.24.0", sha256="df65a3fd8b2fb1a1b17f6d5dcc20c17345f702794784f41f1ca531273c893180")
    version("22.24.0", sha256="5101757e07cb75fc6daf35acad97d46ec4358c1e04782213f75a2821a0ba809e")

    with default_args(deprecated=True):
        version(
            "26.13.1", sha256="60c6cdf11c3e9d5932fccd0eafae77f1152661584e129047684cb8646f228d3e"
        )
        version(
            "26.12.1", sha256="717244a8d757672ec86aae5077fca31e50f84b094441ec51bdf397aab12c304e"
        )
        version(
            "26.3.0", sha256="a3350c1adda81e921c1dae03cbdf0547c29b5ec43b5e00ac66f043a5c76bc74c"
        )
        version(
            "24.22.3", sha256="4690edccae352134bbe31d844b37898f2a28b2c3d67901d0112fb6c4996d556a"
        )
        version(
            "24.22.1", sha256="001773d9bd53fbd27a25efd42aa6a9693ebfe500998ca9bec635e9b6ee79bc91"
        )
        version(
            "24.17.0", sha256="66a10e05fa7875ff1d7d669de405ea6ce8725f2352bd07550f520dea2f880825"
        )
        version(
            "24.14.1", sha256="8298cf1f5774093ca819f41b8dd392fd2cff058688b4d5c8805026352e2d31b3"
        )
        version(
            "24.13.0", sha256="54cb58921b4ce2831c6690ee823a3d39cfbf2b75f4e556c4c2bde90f3d8fd1ca"
        )
        version(
            "24.2.0", sha256="da739aedc45729436587cda9f063b28c1d881a32ba149b0a2f4e8aff55a18929"
        )
        version(
            "22.23.5", sha256="5ae198a2ec0513ea8b7ef28f71094c9a7931a44e4db17b1734d76fe958e0ff36"
        )
        version(
            "22.23.4", sha256="4dd79de8cdc85d65cb32f48a75aee1067bf00bf94b96ecc8e4c2f82f6f0272c2"
        )
        version(
            "22.22.2", sha256="f4b9606f33aef725a77b6292460102b48b80902571a8bb94cd769837ee0577df"
        )
        version(
            "22.16.0", sha256="108f250ff79cc103b464b3ef41fa60f4866e4e6c962117171adaac7325ebdab2"
        )

        version(
            "20.20.2", sha256="8cb85a81f75169eb811f7b2512cf17a646826430debbe016a7461f31e286fdef"
        )
        version(
            "20.18.3", sha256="eba088fa562735140b283c7bb33f53e026ccd5febe68c52c5737ef6e577ec874"
        )
        version(
            "20.18.2", sha256="cf3ef49fafbfee3cdcd936a0d6031341b73bfa6b26a484ea0a4936c26d24b829"
        )
        version(
            "20.18.1", sha256="5bad8ced873eef3b32e7daee703156bce9224920ac6044f4232f5393df0628b8"
        )
        version(
            "20.18.0", sha256="c0819f8fc5038584d24c22002aeffd23f2d4a6fd6b337b30c502cbe4a659720c"
        )
        version(
            "20.17.0", sha256="409bda5f1896c7c20866610d778d1760991884ad2e7940837cd3f2854cf73747"
        )
        version(
            "20.16.0", sha256="8f24bf9abe455a09ab30f9ae8edda1e945ed678a4b1c3b07ee0f901fdc0ff4fd"
        )
        version(
            "20.15.1", sha256="da228a0c27922f02001d9a781793696432096ab2da658eb77d7fc21693f4c5cb"
        )
        version(
            "20.15.0", sha256="01e2c034467a324a33e778c81f2808dff13d289eaa9307d3e9b06c171e4d932d"
        )
        version(
            "18.12.1", sha256="ba8174dda00d5b90943f37c6a180a1d37c861d91e04a4cb38dc1c0c74981c186"
        )
        version(
            "16.18.1", sha256="3d24c9c3a953afee43edc44569045eda56cd45cd58b0539922d17da62736189c"
        )
        version(
            "14.21.1", sha256="76ba961536dc11e4dfd9b198c61ff3399e655eca959ae4b66d926f29bfcce9d3"
        )
        version(
            "14.16.1", sha256="5f5080427abddde7f22fd2ba77cd2b8a1f86253277a1eec54bc98a202728ce80"
        )
        version(
            "14.15.1", sha256="a1120472bf55aea745287693a6651e16973e1008c9d6107df350126adf9716fe"
        )

    conflicts(
        "~openssl",
        when="@20:22.23.3,24:24.22.0,26:26.12.0",
        msg="node-js~openssl bundles compromised eMudhra certs. Us node-js+openssl instead.",
    )

    variant("debug", default=False, description="Include debugger support")
    variant("doc", default=False, description="Compile with documentation")
    variant(
        "icu4c",
        default=False,
        description="Build with support for all locales instead of just English",
    )
    variant(
        "openssl",
        default=True,
        description="Build with Spacks OpenSSL instead of the bundled version",
    )
    variant(
        "zlib", default=True, description="Build with Spacks zlib instead of the bundled version"
    )

    depends_on("c", type="build")  # generated
    depends_on("cxx", type="build")  # generated

    # https://github.com/nodejs/node/blob/master/BUILDING.md#unix-and-macos
    depends_on("gmake@3.81:", type="build")

    # python requirements are based according to
    # https://github.com/spack/spack/pull/47942#discussion_r1875624177
    # https://github.com/nodejs/node/blob/vX.Y.Z/configure
    depends_on("python", type="build")
    depends_on("python@:3.9", when="@14.14.0:14.18.1", type="build")
    depends_on("python@:3.10", when="@14.18.2:14.21.3", type="build")
    depends_on("python@:3.9", when="@15.0.0:15.14.0", type="build")
    depends_on("python@:3.9", when="@16.0.0:16.10.0", type="build")
    depends_on("python@:3.10", when="@16.11.0:16.18.1", type="build")
    depends_on("python@:3.11", when="@16.19.0:16.20.2", type="build")
    depends_on("python@:3.10", when="@17.0.0:18.12.1", type="build")
    depends_on("python@:3.11", when="@18.13.0:18.19.1", type="build")
    depends_on("python@:3.12", when="@18.20.0:18.20.5", type="build")
    depends_on("python@:3.10", when="@19.0.0:19.0.1", type="build")
    depends_on("python@:3.11", when="@19.1.0:20.10.0", type="build")
    depends_on("python@:3.12", when="@20.11.0:20.15.1", type="build")
    depends_on("python@:3.13", when="@20.16.0:20.20.0", type="build")
    depends_on("python@:3.14", when="@20.20.1:20.20.2", type="build")
    depends_on("python@:3.11", when="@21.0.0:21.1.0", type="build")
    depends_on("python@:3.12", when="@21.2.0:22.2.0", type="build")
    depends_on("python@:3.13", when="@22.3.0:22.22.0", type="build")
    depends_on("python@:3.14", when="@22.22.1:22", type="build")
    depends_on("python@3.8:3.13", when="@23", type="build")
    depends_on("python@3.9:3.13", when="@24.0.0:24.13.0", type="build")
    depends_on("python@3.9:3.14", when="@24.13.1:24", type="build")
    depends_on("python@3.9:3.14", when="@25", type="build")
    depends_on("python@3.10:3.15", when="@26", type="build")

    depends_on("libtool", type="build", when=sys.platform != "darwin")
    depends_on("pkgconfig", type="build")
    # depends_on('bash-completion', when="+bash-completion")
    depends_on("icu4c", when="+icu4c")
    depends_on("openssl@1.1:", when="+openssl")
    # OpenSSL 4 support (opaque ASN1_STRING, const X509 APIs) added in
    # https://github.com/nodejs/node/pull/62410, released in 24.15.0 and 25.9.0
    depends_on("openssl@:3", when="@:24.14,25.0:25.8 +openssl")
    depends_on("zlib-api", when="+zlib")

    # https://github.com/nodejs/node/blob/main/BUILDING.md#supported-toolchains
    conflicts("%gcc@:12", when="@23:")
    conflicts("%gcc@:10.0", when="@20:")
    conflicts("%gcc@:8.2", when="@16:")
    conflicts("%gcc@:6.2", when="@12:")
    conflicts("%clang@:19.0", when="@25:")
    conflicts("%apple-clang@:16", when="@24:")
    conflicts("%apple-clang@:11", when="@21:")
    conflicts("%apple-clang@:10", when="@16:")
    conflicts("%apple-clang@:9", when="@13:")

    # https://github.com/nodejs/node/pull/56740
    conflicts("%gcc@15:", when="@20:20.18,22:22.13")

    phases = ["configure", "build", "install"]

    # https://github.com/spack/spack/issues/19310
    conflicts(
        "%gcc@:4.8",
        msg="fails to build with gcc 4.8 (see https://github.com/spack/spack/issues/19310)",
    )

    conflicts(
        "%gcc@14:", when="@:19", msg="fails to build with gcc 14+ due to implicit conversions"
    )

    # See https://github.com/nodejs/node/issues/52223
    patch("fix-old-glibc-random-headers.patch", when="^glibc@:2.24")

    # Work around gcc-12.[1-2] compiler bug
    # See https://github.com/nodejs/node/pull/53728
    # and https://github.com/nodejs/node/issues/53633
    patch("fix-broken-gcc12-pr53728.patch", when="@22.2:22.5")

    # https://github.com/nodejs/node/issues/55596
    # This patch is not sufficient, however, therefore
    # add a conflict with this particular version of gcc
    # until https://github.com/spack/spack/issues/48492 is resolved
    patch("wasm-compiler-gcc11p2.patch", when="@21:22 %gcc@11.2")
    conflicts("%gcc@11.2", when="@21:")

    executables = ["^node$"]

    @classmethod
    def determine_version(cls, exe):
        output = Executable(exe)("--version", output=str, error=str)
        match = re.match(r"v([\d.]+)\s*", output)
        return match.group(1) if match else None

    def setup_build_environment(self, env: EnvironmentModifications) -> None:
        # Force use of experimental Python 3 support
        env.set("PYTHON", self.spec["python"].command.path)
        env.set("NODE_GYP_FORCE_PYTHON", self.spec["python"].command.path)

    def configure_args(self):
        # On macOS, the system libtool must be used
        # So, we ensure that this is the case by...
        if sys.platform == "darwin":
            # Possible output formats:
            #
            # /usr/bin/libtool
            process_pipe = subprocess.Popen(["which", "libtool"], stdout=subprocess.PIPE)
            result_which = process_pipe.communicate()[0].strip()

            # Possible output formats:
            #
            # /usr/bin/libtool
            # libtool: /usr/bin/libtool
            #
            # We specify -M -f (an empty list of man-path entries) to prevent man-page
            # searching to avoid an Illegal seek error processing manpath results in CI,
            # which prevents the last form:
            # libtool: /usr/bin/libtool /Applications/Xcode.app/.../share/man/man1/libtool.1
            process_pipe = subprocess.Popen(
                ["whereis", "-M", "-f", "libtool"], stdout=subprocess.PIPE
            )
            result_whereis_list = process_pipe.communicate()[0].strip().split()
            if len(result_whereis_list) == 1:
                result_whereis = result_whereis_list[0]
            else:
                result_whereis = result_whereis_list[1]

            assert result_which == result_whereis, (
                "On macOS the system libtool must be used. Please (temporarily) remove "
                "\n or its link to libtool from PATH"
            )

        args = [
            "--prefix={0}".format(self.prefix),
            # Note: npm is updated more regularly than node.js, so we build
            # the package instead of using the bundled version
            "--without-npm",
        ]

        if "+debug" in self.spec:
            args.append("--debug")

        if "+openssl" in self.spec:
            args.extend(
                [
                    "--shared-openssl",
                    "--shared-openssl-includes={0}".format(self.spec["openssl"].prefix.include),
                    "--shared-openssl-libpath={0}".format(self.spec["openssl"].prefix.lib),
                    # Always prefer the CA store from our OpenSSL dependency
                    # over the bundled Mozilla snapshot.  The OPENSSLDIR baked
                    # into the shared library already points to the right certs
                    # (mozilla, system, or none) as chosen by the openssl spec.
                    "--openssl-use-def-ca-store",
                ]
            )

        if "+zlib" in self.spec:
            args.extend(
                [
                    "--shared-zlib",
                    "--shared-zlib-includes={0}".format(self.spec["zlib-api"].prefix.include),
                    "--shared-zlib-libpath={0}".format(self.spec["zlib-api"].prefix.lib),
                ]
            )

        if "+icu4c" in self.spec:
            args.append("--with-intl=full-icu")

        return args

    def configure(self, spec, prefix):
        python("configure.py", *self.configure_args())

    def build(self, spec, prefix):
        make()
        if "+doc" in spec:
            make("doc")

    @run_after("build")
    @on_package_attributes(run_tests=True)
    def build_test(self):
        # Note: target "test" requires a full git checkout with linters
        make("test-only")
        make("test-addons")

    def install(self, spec, prefix):
        make("install")
