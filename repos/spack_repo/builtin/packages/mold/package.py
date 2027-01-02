# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems import cargo
from spack_repo.builtin.build_systems.cargo import CargoPackage
from spack_repo.builtin.build_systems.cmake import CMakePackage

from spack.package import *


class Mold(CMakePackage, CargoPackage):
    """mold: A Modern Linker"""

    homepage = "https://github.com/rui314/mold"
    url = "https://github.com/rui314/mold/archive/refs/tags/v1.11.0.tar.gz"

    maintainers("msimberg")

    license("MIT")

    version("3.1.0", sha256="316190e9f5cb3d022f530fd745da2f969d6fcbdc922c7fbd25416f0e608fb399")
    version("2.42.1", sha256="0580221bfdad7148ceeafd0ad3c1c7b3ca9e66b45950405230cc3f81a205c816")
    version("2.42.0", sha256="6c0f3308c5b3159a369202d970922ad819bab1bfcb5a3b3c06a723d19f65373e")
    version("2.41.0", sha256="0a61abac85d818437b425df856822e9d6e9982baeae5a93bcb02fe6c0060c61a")
    version("2.40.4", sha256="69414c702ec1084e1fa8ca16da24f167f549e5e11e9ecd5d70a8dcda6f08c249")
    version("2.40.3", sha256="308c10f480d355b9f9ef8bb414dfb5f4842bee87eb96b6a7666942f4036a0223")
    version("2.40.2", sha256="28c7976c39e53ee440217b6b9f036a8cf13e3b2f93e8da83e19c66f4fc9a774c")
    version("2.40.1", sha256="d1ce09a69941f8158604c3edcc96c7178231e7dba2da66b20f5ef6e112c443b7")
    version("2.40.0", sha256="ee93ef0868cd54d1f30dfba1070dbacf04c1a35428bbea307a4b9242a883ad20")
    version("2.39.1", sha256="231ea3643a14fe5b88478c97b68b31f7c975b57b247a81356ffd889d015b5cc1")
    version("2.38.1", sha256="14bfb259fd7d0a1fdce9b66f8ed2dd0b134d15019cb359699646afeee1f18118")
    version("2.37.1", sha256="b8e36086c95bd51e9829c9755c138f5c4daccdd63b6c35212b84229419f3ccbe")
    version("2.37.0", sha256="28372bbc2ce069aa0362ba84ad5d1b0f2c0bcf84e95a0f533ecf79cb3aff232c")
    version("2.36.0", sha256="3f57fe75535500ecce7a80fa1ba33675830b7d7deb1e5ee9a737e2bc43cdb1c7")
    version("2.35.1", sha256="912b90afe7fde03e53db08d85a62c7b03a57417e54afc72c08e2fa07cab421ff")
    version("2.35.0", sha256="2703f1c88c588523815886478950bcae1ef02190dc4787e0d120a293b1a46e3b")
    version("2.34.1", sha256="a8cf638045b4a4b2697d0bcc77fd96eae93d54d57ad3021bf03b0333a727a59d")
    version("2.34.0", sha256="6067f41f624c32cb0f4e959ae7fabee5dd71dd06771e2c069c2b3a6a8eca3c8c")
    version("2.33.0", sha256="37b3aacbd9b6accf581b92ba1a98ca418672ae330b78fe56ae542c2dcb10a155")
    version("2.32.1", sha256="f3c9a527d884c635834fe7d79b3de959b00783bf9446280ea274d996f0335825")
    version("2.32.0", sha256="4b7e4146ea0f52be9adae8b417399f3676a041e65b55e3f25f088120d30a320b")
    version("2.31.0", sha256="3dc3af83a5d22a4b29971bfad17261851d426961c665480e2ca294e5c74aa1e5")
    version("2.30.0", sha256="6e5178ccafe828fdb4ba0dd841d083ff6004d3cb41e56485143eb64c716345fd")
    version("2.4.1", sha256="c9853d007d6a1b4f3e36b7314346751f4cc91bc43c76e30db51709b53b44dd68")
    version("2.4.0", sha256="be65f3d785d32ece7b3204ecaa57810847fdd25c232cf704cbfff2dafb1ac107")
    version("2.3.0", sha256="6cfc1af0214f993be1b0ae4a2f0278d32b7fc48155c15b2d03758f6d81e7250b")
    version("2.2.0", sha256="78ddddaaa004e50f8d92a13d8e792a46a1b37745fab48d39ad16aeb5a776e7c6")
    version("2.1.0", sha256="a32bec1282671b18ea4691855aed925ea2f348dfef89cb7689cd81273ea0c5df")
    version("2.0.0", sha256="2ae8a22db09cbff626df74c945079fa29c1e5f60bbe02502dcf69191cf43527b")
    version("1.11.0", sha256="99318eced81b09a77e4c657011076cc8ec3d4b6867bd324b8677974545bc4d6f")
    version("1.7.1", sha256="fa2558664db79a1e20f09162578632fa856b3cde966fbcb23084c352b827dfa9")

    build_system(
        conditional("cmake", when="@:2"), conditional("cargo", when="@3:"), default="cargo"
    )

    depends_on("c", type="build")
    depends_on("zlib-api")

    with when("build_system=cmake"):
        depends_on("cxx", type="build")
        depends_on("blake3", when="@2.2:")
        depends_on("mimalloc")
        depends_on("openssl", when="@:2.1")
        depends_on("tbb")
        depends_on("zstd")

    with when("build_system=cargo"):
        depends_on("rust@1.95:", type="build")
        depends_on("pkgconfig", type="build")
        depends_on("coreutils", type="build", when="platform=linux")

    def cmake_args(self):
        return [
            self.define("MOLD_USE_SYSTEM_MIMALLOC", True),
            self.define("MOLD_USE_SYSTEM_TBB", True),
        ]


class CargoBuilder(cargo.CargoBuilder):
    def setup_build_environment(self, env: EnvironmentModifications) -> None:
        super().setup_build_environment(env)
        env.set("MOLD_LIBDIR", self.pkg.prefix.lib)

    def build(self, pkg, spec, prefix):
        with working_dir(self.build_directory):
            pkg.module.cargo("build", "--release", "--locked", *self.std_build_args)

    def install(self, pkg, spec, prefix):
        with working_dir(self.build_directory):
            if spec.satisfies("platform=linux"):
                Executable("./install-mold.sh")(
                    extra_env={"PREFIX": prefix, "MOLD_LIBDIR": prefix.lib, "DESTDIR": ""}
                )
                return

            # Preserve the CMake install layout on the other supported hosts.
            windows = spec.satisfies("platform=windows")
            binary = "mold.exe" if windows else "mold"
            man_dir = prefix.share.man.man1
            doc_dir = prefix.share.doc.mold
            mkdirp(prefix.bin, man_dir, doc_dir)
            install(join_path("target", "release", binary), prefix.bin)
            install("docs/mold.1", man_dir)
            install("LICENSE", doc_dir)
            if windows:
                return

            mkdirp(prefix.libexec.mold)
            symlink("mold", join_path(prefix.bin, "ld.mold"))
            symlink("../../bin/mold", prefix.libexec.mold.ld)
            symlink("mold.1", join_path(man_dir, "ld.mold.1"))
            if not spec.satisfies("platform=darwin"):
                mkdirp(prefix.lib.mold)
                install("target/release/mold-wrapper.so", prefix.lib.mold)
