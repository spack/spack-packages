# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.makefile import MakefilePackage

from spack.package import *


class TreeSitter(MakefilePackage):
    """Tree-sitter is a parser generator tool and an incremental parsing library.
    It can build a concrete syntax tree for a source file and
    efficiently update the syntax tree as the source file is edited."""

    homepage = "https://tree-sitter.github.io/tree-sitter/"
    url = "https://github.com/tree-sitter/tree-sitter/archive/refs/tags/v0.20.1.tar.gz"
    supplier = "Organization: tree-sitter"

    maintainers("albestro")

    license("MIT", checked_by="mcmehrtens")

    version("0.27.3", sha256="4aa0c32f52ea3088a26e96caded6c663ff8f10069a0e11011f15f320c0e0e0d7")
    version("0.26.11", sha256="1bab01ed21464f3272665b9c60e39ee79f68da1333e80b23f2c9356569d06971")
    version("0.26.10", sha256="450cb85fd1af34111eb162e931e0e9e4d4dbf23fc09b9cb56f6299a1a80483b6")
    version("0.26.9", sha256="8e14780500933f43d86662fcaa1b0ce99ebe9c220f4680bc929dce09a0e0cfc6")
    version("0.26.8", sha256="e6826b7533ec3a885aba598377a6d20b5a6321ff3db76968e960c2352d3a5077")
    version("0.26.7", sha256="4343107ad1097a35e106092b79e5dd87027142c6fba5e4486b1d1d44d5499f84")
    version("0.26.6", sha256="b4218185a48a791d4022ab3969709e271a70a0253e94792abbcf18d7fcf4291c")
    version("0.26.5", sha256="8e012493b2103e0471d3aba8048b73bc1a3138132974e2fd8bfb89a63e62f478")
    version("0.26.4", sha256="08932434d4cf8472a63579253937c302dd97765c65febd59631860905fd3cbf7")
    version("0.26.3", sha256="7f4a7cf0a2cd217444063fe2a4d800bc9d21ed609badc2ac20c0841d67166550")
    version("0.26.2", sha256="3cda4166a049fc736326941d6f20783b698518b0f80d8735c7754a6b2d173d9a")
    version("0.25.3", sha256="862fac52653bc7bc9d2cd0630483e6bdf3d02bcd23da956ca32663c4798a93e3")
    version("0.25.2", sha256="26791f69182192fef179cd58501c3226011158823557a86fe42682cb4a138523")
    version("0.25.1", sha256="99a2446075c2edf60e82755c48415d5f6e40f2d9aacb3423c6ca56809b70fe59")
    version("0.25.0", sha256="3729e98e54a41a4c03f4f6c0be580d14ed88c113d75acf15397b16e05cf91129")
    version("0.24.7", sha256="7cbc13c974d6abe978cafc9da12d1e79e07e365c42af75e43ec1b5cdc03ed447")
    version("0.24.6", sha256="03c7ee1e6f9f4f3821fd4af0ae06e1da60433b304a73ff92ee9694933009121a")
    version("0.24.5", sha256="b5ac48acf5a04fd82ccd4246ad46354d9c434be26c9606233917549711e4252c")
    version("0.24.4", sha256="d704832a6bfaac8b3cbca3b5d773cad613183ba8c04166638af2c6e5dfb9e2d2")
    version("0.24.3", sha256="0a8d0cf8e09caba22ed0d8439f7fa1e3d8453800038e43ccad1f34ef29537da1")
    version("0.24.2", sha256="199da041ac7ef62bccdda9b7bec28aafa073f7eea2677680aa7992d503c9cc64")
    version("0.22.6", sha256="e2b687f74358ab6404730b7fb1a1ced7ddb3780202d37595ecd7b20a8f41861f")
    version("0.22.5", sha256="6bc22ca7e0f81d77773462d922cf40b44bfd090d92abac75cb37dbae516c2417")
    version("0.22.4", sha256="919b750da9af1260cd989498bc84c63391b72ee2aa2ec20fc84882544eb7a229")
    version("0.22.3", sha256="b394b948646e67c81319f3b859a09b50280b16c66b4445ae1958b35aa4eed586")
    version("0.22.2", sha256="0c829523b876d4a37e1bd46a655c133a93669c0fe98fcd84972b168849c27afc")
    version("0.22.1", sha256="b21065e78da33e529893c954e712ad15d9ad44a594b74567321d4a3a007d6090")
    version("0.22.0", sha256="1cc0c832c6cc3d04f0b702247fac3dac45f958b0ee1f946619b7ae7b67258060")
    version("0.21.0", sha256="6bb60e5b63c1dc18aba57a9e7b3ea775b4f9ceec44cc35dac4634d26db4eb69c")
    version("0.20.9", sha256="9b2fd489a7281e3a7e5e7cbbf3a974e5a6a115889ae65676d61b79bdae96464e")
    version("0.20.8", sha256="6181ede0b7470bfca37e293e7d5dc1d16469b9485d13f13a605baec4a8b1f791")
    version("0.20.7", sha256="b355e968ec2d0241bbd96748e00a9038f83968f85d822ecb9940cbe4c42e182e")
    version("0.20.6", sha256="4d37eaef8a402a385998ff9aca3e1043b4a3bba899bceeff27a7178e1165b9de")
    version("0.20.4", sha256="979ad0b36eb90975baf0c65d155d106276cac08afb1c2fe0ad54d4b7d498ce39")
    version("0.20.3", sha256="ab52fe93e0c658cff656b9d10d67cdd29084247052964eba13ed6f0e9fa3bd36")
    version("0.20.2", sha256="2a0445f8172bbf83db005aedb4e893d394e2b7b33251badd3c94c2c5cc37c403")
    version("0.20.1", sha256="12a3f7206af3028dbe8a0de50d8ebd6d7010bf762db918acae76fc7585f1258d")

    variant("cli", default=False, description="Build CLI tool")

    depends_on("c", type="build")

    with when("+cli"):
        depends_on("rust", type="build")

        # minimum rust versions from `rust-version` in the upstream Cargo.toml
        depends_on("rust@1.90:", type="build", when="@0.27:")
        depends_on("rust@1.84:", type="build", when="@0.26")
        depends_on("rust@1.82:", type="build", when="@0.25")
        depends_on("rust@1.74.1:", type="build", when="@0.22:0.24")
        depends_on("rust@1.70:", type="build", when="@0.21")
        depends_on("rust@1.65:", type="build", when="@0.20.8:0.20")

        # tree-sitter-cli needs a c compiler and a javascript runtime
        # https://tree-sitter.github.io/tree-sitter/creating-parsers/1-getting-started.html#dependencies
        depends_on("c", type="run")
        depends_on("node-js", type="run")

        # tree-sitter-cli depends on rust-bindgen, which needs libclang (transitive dependency)
        # https://github.com/rust-lang/rust-bindgen/blob/main/book/src/requirements.md#clang
        depends_on("llvm@9: +clang", type="build")

    patch(
        "https://github.com/tree-sitter/tree-sitter/pull/5226.patch?full_index=1",
        sha256="f690ba222c524f93f9dd1b679b46384ace53f184f9836d26e028ac6e4087fe8a",
        when="@0.26:0.26.3",
    )

    def flag_handler(self, name, flags):
        # Starting from 0.25 endianness is taken into account using system headers
        #   https://github.com/tree-sitter/tree-sitter/pull/3740
        # but GLIBC provides them according to some defines that changed over time.
        #   https://www.sourceware.org/glibc/wiki/Release/2.20#Deprecation_of__BSD_SOURCE_and__SVID_SOURCE_feature_macros
        if name == "cflags" and self.spec.satisfies("@0.25 ^glibc@:2.19"):
            flags.append("-D_BSD_SOURCE")
        return (flags, None, None)

    def setup_build_environment(self, env):
        env.set("PREFIX", self.prefix)

    def install(self, spec, prefix):
        super().install(spec, prefix)

        if spec.satisfies("+cli"):
            cargo = Executable("cargo")
            if spec.satisfies("@0.26:"):
                crate_cli_path = "crates/cli"
            else:
                crate_cli_path = "cli"

            cargo("install", "--locked", "--root", prefix, "--path", crate_cli_path)
