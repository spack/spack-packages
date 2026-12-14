# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.go import GoPackage

from spack.package import *


class Gh(GoPackage):
    """GitHub's official command line tool."""

    homepage = "https://github.com/cli/cli"
    url = "https://github.com/cli/cli/archive/refs/tags/v2.0.0.tar.gz"

    maintainers("lcnzg")

    license("MIT")

    version("2.108.0", sha256="930990fcedc2df8f434a0552c84619465bae4934713c04a5dc8286e5027d7b99")
    with default_args(deprecated=True):
        version(
            "2.96.0", sha256="8d80d0aeccea7bec8024f8c30365bbfa76852901f2b2cb0afb7ab2cbf6d317c2"
        )
        version(
            "2.93.0", sha256="8f3369ade41fe7a04ff93ec6029d5b0a8a94ccb4bb59f338d5c445aa695f0753"
        )
        version(
            "2.92.0", sha256="ad18928ce4e2695d7fc1adefa0f5e0496e570a430016cee4c22d7bf87e5d9c1d"
        )
        version(
            "2.90.0", sha256="87a6a3b3df1155e9d253ec6ae273d9e018773498b7ce7570f896a7cb75b64e39"
        )
        version(
            "2.89.0", sha256="bc9c11f75e4aeb7e1f0bd5f543a3edabb8958655025f8cdc3d9bbe14435a7441"
        )
        version(
            "2.79.0", sha256="2408f3f5d69ea7efde1f174ee058ca011b8ab24e583178c6f090f3e91767bda4"
        )
        version(
            "2.76.2", sha256="6aee5afebdabd33f4c5e8604a9b7fa55e5bbac2a5cd36101cc221c990320c8b3"
        )
        version(
            "2.74.2", sha256="58d383e75e1a6f3eb5e5694f232d1ed6f7f53681fda9c6a997e6e1be344edd94"
        )
        version(
            "2.74.1", sha256="ac894d0f16f78db34818c396aad542b1512a776b925a7639d5d5a30d205a103b"
        )
        version(
            "2.74.0", sha256="b13e60f114388cbc20ba410d57b43f262814dec7d3e37363accfd525c6885d3b"
        )
        version(
            "2.72.0", sha256="5a2cd4f2601d254d11a55dab463849ccccb5fa4bdcaa72b792ea9c3bf8c67d23"
        )
        version(
            "2.70.0", sha256="9e2247e5b31131fd4ac63916b9483a065fcfb861ebb93588cf2ff42952ae08c5"
        )
        version(
            "2.69.0", sha256="e2deb3759bbe4da8ad4f071ca604fda5c2fc803fef8b3b89896013e4b1c1fe65"
        )
        version(
            "2.63.2", sha256="2578a8b1f00cb292a8094793515743f2a86e02b8d0b18d6b95959ddbeebd6b8d"
        )
        version(
            "2.63.1", sha256="b9a90118dfb46204dbcc0d09c2073d48f35b6f640b4db33fbaa24892fed56c8d"
        )
        version(
            "2.63.0", sha256="c5309db9707c9e64ebe264e1e2d0f893ecead9056d680b39a565aaa5513d2947"
        )
        version(
            "2.62.0", sha256="8b0d44a7fccd0c768d5ef7c3fbd274851b5752084e47761f146852de6539193e"
        )
        version(
            "2.61.0", sha256="bf134281db2b65827426e3ad186de55cb04d0f92051ca2e6bd8a7d47aabe5b18"
        )
        version(
            "2.60.1", sha256="9e9337c2564894c4cd32b2ac419611263c3e870e95567811365aacd4be5dd51d"
        )
        version(
            "2.60.0", sha256="1936a80a668caef437b2f409eaa10e48613a3502db7da9eea011b163769218a7"
        )
        version(
            "2.59.0", sha256="d24ed01e5aa1e8f42b397333462f9cd5c54e4845a5142044381fc8eb713fa001"
        )
        version(
            "2.58.0", sha256="90894536c797147586db775d06ec2040c45cd7eef941f7ccbea46f4e5997c81c"
        )
        version(
            "2.50.0", sha256="683d0dee90e1d24a6673d13680e0d41963ddc6dd88580ab5119acec790d1b4d7"
        )
        version(
            "2.49.2", sha256="e839ea302ad99b70ce3efcb903f938ecbbb919798e49bc2f2034ad506ae0b0f5"
        )
        version(
            "2.43.1", sha256="1ea3f451fb7002c1fb95a7fab21e9ab16591058492628fe264c5878e79ec7c90"
        )
        version(
            "2.32.1", sha256="1d569dc82eb6520e6a8959568c2db84fea3bbaab2604c8dd5901849d320e1eae"
        )
        version(
            "2.28.0", sha256="cf3c0fb7f601d717d8b5177707a197c49fd426f5dc3c9aa52a932e96ba7166af"
        )
        version(
            "2.25.1", sha256="d3b28da03f49600697d2e80c2393425bd382e340040c34641bf3569593c7fbe8"
        )
        version(
            "2.25.0", sha256="b445dbb863643d30cc7991b134c694ea14492e7fac363a9e2648f245f67184f7"
        )
        version(
            "2.24.3", sha256="f5c8a273d3adabee9d4a07d38e738df589f1e9dcdae03f9c7b8e3d8aa4b58cf4"
        )
        version(
            "2.23.0", sha256="1e9f92a47caa92efedc06b22cfe9c951c5163c4a9bc60a45d477fd5d9b592e54"
        )
        version("2.5.1", sha256="89aac9c35ad875f1b17144bf9fcbfa7231554d4abce187d9277fcc83da846e4a")
        version("2.5.0", sha256="4e9d1cbcdd2346cab5b7fc176cd57c07ed3628a0241fad8a48fe4df6a354b120")
        version("2.4.0", sha256="3c87db4d9825a342fc55bd7f27461099dd46291aea4a4a29bb95d3c896403f94")
        version("2.3.0", sha256="56bcf353adc17c386377ffcdfc980cbaff36123a1c1132ba09c3c51a7d1c9b82")
        version("2.2.0", sha256="597c6c1cde4484164e9320af0481e33cfad2330a02315b4c841bdc5b7543caec")
        version("2.1.0", sha256="4b353b121a0f3ddf5046f0a1ae719a0539e0cddef27cc78a1b33ad7d1d22c007")
        version("2.0.0", sha256="5d93535395a6684dee1d9d1d3cde859addd76f56581e0111d95a9c685d582426")
        version(
            "1.14.0", sha256="1a99050644b4821477aabc7642bbcae8a19b3191e9227cd8078016d78cdd83ac"
        )
        version(
            "1.13.1", sha256="1a19ab2bfdf265b5e2dcba53c3bd0b5a88f36eff4864dcc38865e33388b600c5"
        )

    conflicts("platform=darwin", when="@2.28.0")

    depends_on("go@1.27.3:", type="build", when="@2.108:")
    depends_on("go@1.27:", type="build", when="@2.101:")
    depends_on("go@1.26.4:", type="build", when="@2.94.0:")
    depends_on("go@1.26.3:", type="build", when="@2.93.0:")
    depends_on("go@1.26:", type="build", when="@2.92.0:")
    depends_on("go@1.26.1:", type="build", when="@2.89.0:")
    depends_on("go@1.24:", type="build", when="@2.74.2:")
    depends_on("go@1.23:", type="build", when="@2.66:")
    depends_on("go@1.22.5:", type="build", when="@2.56:")
    depends_on("go@1.22:", type="build", when="@2.47:")
    depends_on("go@1.21:", type="build", when="@2.33:")
    depends_on("go@1.19:", type="build", when="@2.21:")
    depends_on("go@1.18:", type="build", when="@2.10:")
    depends_on("go@1.16:", type="build")

    build_directory = "cmd/gh"

    @property
    def ldflags(self):
        version_path = go("list", "../../internal/build", output=str).strip()
        return [f"-X {version_path}.Version={self.spec.version}"]

    @property
    def check_args(self):
        args = super().check_args
        skip_tests = (
            "TestHasNoActiveToken|TestTokenStoredIn.*|"
            "TestSwitchUser.*|TestSwitchClears.*|"
            "TestTokenWorksRightAfterMigration|"
            "Test_loginRun.*|Test_logoutRun.*|Test_refreshRun.*|"
            "Test_setupGitRun.*|Test_CheckAuth|TestSwitchRun.*|"
            "Test_statusRun.*|TestTokenRun.*"
        )
        args.extend([f"-skip={skip_tests}", "./..."])
        return args

    @run_after("install")
    def install_completions(self):
        gh = Executable(self.prefix.bin.gh)

        mkdirp(bash_completion_path(self.prefix))
        with open(bash_completion_path(self.prefix) / "gh", "w") as file:
            gh("completion", "-s", "bash", output=file)

        mkdirp(fish_completion_path(self.prefix))
        with open(fish_completion_path(self.prefix) / "gh.fish", "w") as file:
            gh("completion", "-s", "fish", output=file)

        mkdirp(zsh_completion_path(self.prefix))
        with open(zsh_completion_path(self.prefix) / "_gh", "w") as file:
            gh("completion", "-s", "zsh", output=file)
