# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

import tempfile

from spack_repo.builtin.build_systems.python import PythonPackage, PythonPipBuilder

from spack.package import *


class PyKeras(PythonPackage):
    """Multi-backend Keras.

    Keras 3 is a multi-backend deep learning framework, with support for
    JAX, TensorFlow, PyTorch, and OpenVINO (for inference-only).
    """

    homepage = "https://keras.io"
    git = "https://github.com/keras-team/keras.git"
    pypi = "keras/keras-3.0.0.tar.gz"
    tags = ["e4s"]

    license("Apache-2.0")
    maintainers("adamjstewart")

    version("3.16.0", sha256="508d8d8ac8a98f5929b7dcca6612337605e04a81e51ded3418ae19e463ab02c0")
    with default_args(deprecated=True):
        # https://github.com/keras-team/keras/security/advisories/GHSA-h9wx-xjg7-vr2f
        version(
            "3.15.1", sha256="92ae7c1dd7f61041953dc2d42253181ee099086f0b58ae36fcf98147a6f08a29"
        )
        # CVE-2026-12484: https://huntr.com/bounties/ab14df49-13b5-4442-b754-3189430bfa28
        version(
            "3.15.0", sha256="0123749ac2a704d63f691994b18e432e006cb8ae910cc0ea7035d777aed9c00d"
        )
        version(
            "3.14.1", sha256="ef479173102ad29db89b53c232efdc3fb5ad57c28bc27ead59f3e78a1eecd05b"
        )
        version(
            "3.12.4", sha256="4b192bc123854d5b70ccd07c79a77119fe20deb79ddd02c4c73f821bd838b1b3"
        )
        version(
            "3.12.3", sha256="02a3c57d1019f67f1c006fe3333cd5f0c2d38c3f82321b8ebe5929f23b1734cf"
        )
        # https://advisories.gitlab.com/pypi/keras/CVE-2026-12480/
        # https://advisories.gitlab.com/pypi/keras/CVE-2026-9335/
        version(
            "3.14.0", sha256="86fcf8249a25264a566ac393c287c7ad657000e5e62615dcaad4b3472a17aeda"
        )
        version(
            "3.13.2", sha256="62f0123488ac87c929c988617e14f293f7bc993811837d08bb37eff77adc85a9"
        )
        version(
            "3.12.2", sha256="e19c7c7f8f2a81e44d4f203e567731a15a270d8ef351060982b45a1fafdf3fce"
        )
        # CVE-2026-1462: https://huntr.com/bounties/7e78d6f1-6977-4300-b595-e81bdbda331c
        # https://www.cvedetails.com/cve/CVE-2026-1669/
        version(
            "3.13.1", sha256="670c726dfc9c357fe7ae5ef1c15d8f61ee7fbb40ae9a091a458ec6444a772480"
        )
        # https://www.cvedetails.com/cve/CVE-2026-0897/
        version(
            "3.13.0", sha256="ec51ad2ffcef086d0e3077ac461fa9e3bc54f91d94b49b7c9a84c9af7f54cf5e"
        )
        version(
            "3.12.1", sha256="3cb760b3fec105db4d893dd717daafdd0e35457a8201502c1ba8bedfaf334a71"
        )
        version(
            "3.12.0", sha256="536e3f8385a05ae04e82e08715a1a59988578087e187b04cb0a6fad11743f07f"
        )
        # https://www.cvedetails.com/cve/CVE-2025-12060/
        # https://www.cvedetails.com/cve/CVE-2025-12058/
        version(
            "3.11.3", sha256="efda616835c31b7d916d72303ef9adec1257320bc9fd4b2b0138840fc65fb5b7"
        )
        # https://www.cvedetails.com/cve/CVE-2025-49655/
        # https://www.cvedetails.com/cve/CVE-2025-9905/
        version(
            "3.11.2", sha256="b78a4af616cbe119e88fa973d2b0443b70c7f74dd3ee888e5026f0b7e78a2801"
        )
        version(
            "3.11.1", sha256="7a27f384467fa8d0b0281665b52efd6bd948f20854099e35929786ce44d847f0"
        )
        version(
            "3.11.0", sha256="f5dfeaf4fcaea180e032f7c1e373f1868961e2940dcfcaaf9a5b711baf41bd60"
        )
        # https://www.cvedetails.com/cve/CVE-2025-9906/
        # https://www.cvedetails.com/cve/CVE-2025-8747/
        version(
            "3.10.0", sha256="6e9100bf66eaf6de4b7f288d34ef9bb8b5dcdd62f42c64cfd910226bb34ad2d2"
        )
        version("3.9.2", sha256="322aab6418ee3de1e2bd0871b60a07f0e444e744a7e8cba79af8b42408879ecf")
        version("3.9.1", sha256="1ba893820258d4eab9a5a94a6faae2d8f4b134019d0bfa19868606b6381502ff")
        version("3.9.0", sha256="b5bf04e7c64c3176eda5124d035005bb7a676fb505f42496c7b03a99d5683652")
        version("3.8.0", sha256="6289006e6f6cb2b68a563b58cf8ae5a45569449c5a791df6b2f54c1877f3f344")
        # https://www.cvedetails.com/cve/CVE-2025-1550/
        # https://www.cvedetails.com/cve/CVE-2024-55459/
        version("3.7.0", sha256="a4451a5591e75dfb414d0b84a3fd2fb9c0240cc87ebe7e397f547ce10b0e67b7")
        version("3.6.0", sha256="405727525a3522ed8f9ec0b46e0667e4c65fcf714a067322c16a00d902ded41d")
        version("3.5.0", sha256="53ae4f9472ec9d9c6941c82a3fda86969724ace3b7630a94ba0a1f17ba1065c3")
        version("3.4.1", sha256="34cd9aeaa008914715149234c215657ca758e1b473bd2aab2e211ac967d1f8fe")
        version("3.4.0", sha256="c4b05b150b1c4df27b4a17efd137b2d5e20f385f146fd48636791d675e75059d")
        version("3.3.3", sha256="f2fdffc8434fd77045cf8fb21816dbaa2308d5f76974ca924b2f60b40433b1a0")
        version("3.3.2", sha256="e7e2ccba2dfe2cf10b82e3c75ea971b82a4c62560dc562c43b33f7790127c92f")
        version("3.3.1", sha256="03531beb01b108b867683762ceaacd0f28efc40cb92eee3c8c988b80cf718bbe")
        version("3.3.0", sha256="46763bd84696aa5e326734ee0ccfde12bef73b27f1e5e241bbf539cb6411e78d")
        version("3.2.1", sha256="966abbf0dfc1f9725f6293fb2a04ec83f56cd2a800990b38d1a03041255214a7")
        version("3.2.0", sha256="e3ff572c872ebb24d2ae62d4e12c3579ccd0019d0f0adaf3cb7dc610e77e84c1")
        version("3.1.1", sha256="55558ea228dc38e7667874fd2e83eaf7faeb026e2e8615b36a8616830f7e303b")
        version("3.1.0", sha256="cac46e053f0493da313e7c9b16379a532b1a38f9f19c7a5fe4578759f4c6aa4d")
        version("3.0.5", sha256="df3d3795e12c3f6035e811c43c13f1eb41e37241796a0fea120ede4ebe1c4496")
        version("3.0.4", sha256="ff2204792582e3889c51c77722cc6e8258dbb1ece7db192f5a9bcd1887cf3385")
        version("3.0.3", sha256="1e455a82be63b7fb4f699e26bd1e04b7dbcbf66fa3a799117afca9ab067b5d61")
        version("3.0.2", sha256="526b6c053cdd880a33467c5bfd5c460a5bdc0c58869c2683171c2dec2ad3c2d0")
        version("3.0.1", sha256="d993721510fa654582132192193f69b1b3165418a6e00a73c3edce615b3cc672")
        version("3.0.0", sha256="82a9fa4b32a049b38151d11188ed15d74f21f853f163e78da0950dce1f244ccc")
        # Technically no CVEs, just deprecated due to age
        version(
            "2.15.0", sha256="b281ce09226576e0593b8dab0d9e5d42c334e053ce6f4f154dc6cd745ab93d2f"
        )
        version(
            "2.14.0", sha256="a845d446b6ae626f61dde5ab2fa952530b6c17b4f9ed03e9362bd20172d00cca"
        )
        version(
            "2.13.1", sha256="b3591493cce75a69adef7b192cec6be222e76e2386d132cd4e34aa190b0ecbd5"
        )
        # https://www.cvedetails.com/cve/CVE-2024-3660/
        version(
            "2.12.0", sha256="6336cebb6b2b0a91f7efd3ff3a9db3a94f2abccf07a40323138afb80826aec62"
        )
        version(
            "2.11.0", sha256="e7a7c4199ac76ea750d145c1d84ae1b932e68b9bca34e83596bd66b2fc2ad79e"
        )
        version(
            "2.10.0", sha256="b1d8d9358700f4a585455854a142d88cc987419c1638ef935b440842d593ad04"
        )
        version("2.9.0", sha256="90226eaa0337573304f3e5ab44d4d9e3a65fe002776c5cbd0f65b738152c1084")
        version("2.8.0", sha256="5e777b0101d8385d3a90fc9056f1b2f6313f2c830d2e8181828b300c9229ec0c")
        version("2.7.0", sha256="7502746467ab15184e2e267f13fbb2c3f33ba24f8e02a097d229ba376dabaa04")
        version("2.6.0", sha256="15586a3f3e1ed9182e6e0d4c0dbd052dfb7250e779ceb7e24f8839db5c63fcae")
        version("2.4.3", sha256="fedd729b52572fb108a98e3d97e1bac10a81d3917d2103cc20ab2a5f03beb973")
        version("2.4.2", sha256="e26bc51b7b8fb7add452cdf6fba77d6509e6c78b9d9ef5fd32fe132c6d9182d2")
        version("2.4.1", sha256="e282cc9c5c996043b21d045765c0c5bf541c1879232a97a574c51af0ce132cb1")
        version("2.4.0", sha256="e31c6d2910767ab72f630309286fb7bf5476810dd64fde3e254054478442e9b0")
        version("2.3.1", sha256="321d43772006a25a1d58eea17401ef2a34d388b588c9f7646c34796151ebc8cc")
        version("2.3.0", sha256="a0d6ecf1d71cd0b85ea1da27ea7314a9d4723f5b468b7cedd87dcad0a491b354")
        version("2.2.5", sha256="0fb448b95643a708d25d2394183a2f3a84eefb55fb64917152a46826990113ea")
        version("2.2.4", sha256="90b610a3dbbf6d257b20a079eba3fdf2eed2158f64066a7c6f7227023fd60bc9")
        version("2.2.3", sha256="694aee60a6f8e0d3d6d3e4967e063b4623e3ca90032f023fd6d16bb5f81d18de")
        version("2.2.2", sha256="468d98da104ec5c3dbb10c2ef6bb345ab154f6ca2d722d4c250ef4d6105de17a")
        version("2.2.1", sha256="0d3cb14260a3fa2f4a5c4c9efa72226ffac3b4c50135ba6edaf2b3d1d23b11ee")
        version("2.2.0", sha256="5b8499d157af217f1a5ee33589e774127ebc3e266c833c22cb5afbb0ed1734bf")

    # keras/src/backend/config.py
    # TODO: add mlx backend (keras 3.16+)
    # TODO: add openvino backend (keras 3.8+)
    # TODO: add paddle backend (keras 3.16+)
    variant(
        "backend",
        default="tensorflow",
        description="Backend library. Set KERAS_BACKEND with first value.",
        values=["jax", "numpy", "tensorflow", "torch"],
        multi=True,
        when="@3:",
    )

    # pyproject.toml
    with default_args(type="build"):
        depends_on("py-setuptools@61:", when="@3.7:")
        depends_on("py-setuptools")

    with default_args(type=("build", "run")):
        # https://github.com/keras-team/keras/releases/tag/v3.15.1
        depends_on("python@:3.13", when="@:3.15.0")
        depends_on("python@3.11:", when="@3.13:")
        depends_on("python@3.10:", when="@3.11:")
        depends_on("python@3.9:", when="@3:")
        depends_on("python@3.8:", when="@2.12:")
        depends_on("py-absl-py", when="@2.6:")
        depends_on("py-numpy")
        depends_on("py-rich", when="@3:")
        depends_on("py-namex", when="@3:")
        depends_on("py-h5py")
        depends_on("py-optree", when="@3.1:")
        depends_on("py-ml-dtypes", when="@3.0.5:")
        depends_on("py-packaging", when="@3.4:")

    # https://github.com/keras-team/keras#backend-compatibility-table
    with default_args(type="run"):
        with when("backend=jax"):
            depends_on("py-jax@0.4.20:", when="@3.0:")

        with when("backend=tensorflow"):
            depends_on("py-tensorflow@2.16.1:", when="@3.0:")

        with when("backend=torch"):
            depends_on("py-torch@2.6:", when="@3.16:")
            depends_on("py-torch@2.1:", when="@3.0:")

        # with when("backend=mlx"):
        #     depends_on("keras-mlx@3.16:3", when="@3.16:")
        #
        # with when("backend=openvino"):
        #     depends_on("keras-openvino@3.16:3", when="@3.16:")
        #     depends_on("openvino@2025.3:", when="@3.8:3.15")
        #
        # with when("backend=paddle"):
        #     depends_on("keras-paddle", when="@3.16:")

    # Historical dependencies
    with default_args(type="build"):
        depends_on("bazel", when="@2.5:2")
        depends_on("protobuf", when="@2.5:2")

    with default_args(type=("build", "run")):
        depends_on("pil", when="@:2")
        depends_on("py-dm-tree", when="@3.0")
        # https://github.com/keras-team/keras/issues/19691
        depends_on("py-numpy@:1", when="@:3.4")
        depends_on("py-portpicker", when="@2.10:2")
        depends_on("py-pydot", when="@:2")
        depends_on("py-pyyaml", when="@:2")
        depends_on("py-six", when="@:2")

        for minor_ver in range(6, 16):
            depends_on("py-tensorflow@2.{}".format(minor_ver), when="@2.{}".format(minor_ver))
            depends_on("py-tensorboard@2.{}".format(minor_ver), when="@2.{}".format(minor_ver))

    @property
    def skip_modules(self):
        modules = []
        if not self.spec.satisfies("backend=jax"):
            modules.extend(["keras.src.backend.jax", "keras.src.backend.numpy"])
        if not self.spec.satisfies("backend=openvino"):
            modules.append("keras.src.backend.openvino")
        if not self.spec.satisfies("backend=tensorflow"):
            modules.append("keras.src.backend.tensorflow")
        if not self.spec.satisfies("backend=torch"):
            modules.extend(["keras.src.backend.torch", "keras.src.backend.torch.optimizers"])
        return modules

    def url_for_version(self, version):
        if version >= Version("3"):
            url = "https://files.pythonhosted.org/packages/source/k/keras/keras-{}.tar.gz"
        elif version >= Version("2.6"):
            url = "https://github.com/keras-team/keras/archive/refs/tags/v{}.tar.gz"
        else:
            url = "https://files.pythonhosted.org/packages/source/k/keras/Keras-{}.tar.gz"
        return url.format(version)

    def setup_run_environment(self, env: EnvironmentModifications) -> None:
        if self.spec.satisfies("@3:"):
            env.set("KERAS_BACKEND", self.spec.variants["backend"].value[0])

    @when("@2.5:2")
    def patch(self):
        infile = join_path(self.package_dir, "protobuf_build.patch")
        with open(infile, "r") as source_file:
            text = source_file.read()
        with open("keras/keras.bzl", mode="a") as f:
            f.write(text)

        filter_file(
            'load("@com_google_protobuf//:protobuf.bzl", "py_proto_library")',
            'load("@org_keras//keras:keras.bzl", "py_proto_library")',
            "keras/protobuf/BUILD",
            string=True,
        )

    @when("@2.5:2")
    def install(self, spec, prefix):
        self.tmp_path = tempfile.mkdtemp(prefix="spack")
        env["HOME"] = self.tmp_path

        args = [
            # Don't allow user or system .bazelrc to override build settings
            "--nohome_rc",
            "--nosystem_rc",
            # Bazel does not work properly on NFS, switch to /tmp
            "--output_user_root=" + self.tmp_path,
            "build",
            # Spack logs don't handle colored output well
            "--color=no",
            "--jobs={0}".format(make_jobs),
            # Enable verbose output for failures
            "--verbose_failures",
            "--spawn_strategy=local",
            # bazel uses system PYTHONPATH instead of spack paths
            "--action_env",
            "PYTHONPATH={0}".format(env["PYTHONPATH"]),
            "//keras/tools/pip_package:build_pip_package",
        ]

        bazel(*args)

        build_pip_package = Executable("bazel-bin/keras/tools/pip_package/build_pip_package")
        buildpath = join_path(self.stage.source_path, "spack-build")
        build_pip_package("--src", buildpath)

        with working_dir(buildpath):
            pip(*PythonPipBuilder.std_args(), f"--prefix={self.prefix}", ".")
        remove_linked_tree(self.tmp_path)
