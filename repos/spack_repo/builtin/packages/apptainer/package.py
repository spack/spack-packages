# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from glob import glob
from os.path import basename

from spack_repo.builtin.packages.singularityce.package import SingularityBase

from spack.package import *


# Apptainer is the new name of Singularity, piggy-back on the original package
class Apptainer(SingularityBase):
    """Apptainer is an open source container platform designed to be simple, fast, and
    secure. Many container platforms are available, but Apptainer is designed for
    ease-of-use on shared systems and in high performance computing (HPC)
    environments.

    Needs post-install chmod/chown steps to enable full functionality.
    See package definition or `spack-build-out.txt` build log for details,
    e.g.:

        tail -15 $(spack location -i apptainer)/.spack/spack-build-out.txt
    """

    homepage = "https://apptainer.org"
    url = "https://github.com/apptainer/apptainer/releases/download/v1.0.2/apptainer-1.0.2.tar.gz"
    git = "https://github.com/apptainer/apptainer.git"

    maintainers("wdconinc")

    license(
        "BSD-3-Clause AND BSD-3-Clause-LBNL"
        " AND BSD-2-Clause AND Apache-2.0 AND MIT AND MPL-2.0 AND Unlicense",
        checked_by="tgamblin",
    )

    version("main", branch="main", get_full_repo=True)  # apptainer version uses git describe
    version("1.6.1", sha256="93f6ac63d59ab68ec618b857c38be8faf7e12d857c1129c40e01661fa39ba8b9")
    # https://github.com/apptainer/apptainer/security/advisories/GHSA-8mmh-fcmf-f73r
    version(
        "1.6.0",
        sha256="1d3d1206179fbb2b84b9c0a473a51ffd6fd7826fcfaa76a11a97ef2a209fee98",
        deprecated=True,
    )
    # https://github.com/apptainer/apptainer/security/advisories/GHSA-52rx-ccm8-39xv
    version(
        "1.5.5",
        sha256="d61347c9e554954ae662f40077a163d2af6422e65bbd254797606a8a36cf31c6",
        deprecated=True,
    )
    version(
        "1.5.4",
        sha256="ec1f51e696ba384f90bc7ab2c7a438fee70da98763d001b8f3175d14a91cfcf6",
        deprecated=True,
    )
    # local privilege escalation for suid enabled builds in the 1.5.x series
    # https://github.com/apptainer/apptainer/security/advisories/GHSA-4wg8-vhjg-jq8p
    version(
        "1.5.3",
        sha256="5a3bf360a5240086324aa7f7005ab7eeee91095e2091078b3f9783eaf6e7288a",
        deprecated=True,
    )
    version(
        "1.5.2",
        sha256="0dc689f4b1036941837f38376313082d953eec920520e295525d89e0f0e04f98",
        deprecated=True,
    )
    version(
        "1.5.1",
        sha256="ae00a6a2f1949a8f245c082660fd2990d61a6543159c9a28eede7966d89efe62",
        deprecated=True,
    )
    version(
        "1.5.0",
        sha256="36d67d57ef959397fa4f59169cf7deb92220537160e761e0c1cff84624ad81e3",
        deprecated=True,
    )
    version(
        "1.4.4",
        sha256="eb806e22dabfb6549c398b55e50c747e4c51b57f8879da9e29813de40af54b48",
        deprecated=True,
    )
    version(
        "1.4.3",
        sha256="dfb85b8ad48bd366245c7f6a1d0b56d2ce480cfdf18d7a64397098184b4ade90",
        deprecated=True,
    )
    version(
        "1.4.2",
        sha256="6dda1dd2ca8e42ed7f498d2bc8574f01d7ad3db68494e453639d76aef4424d1d",
        deprecated=True,
    )
    version(
        "1.4.1",
        sha256="77f25c756397a0886baf462ffdde0e21fe528063505c67a51460c165094d166d",
        deprecated=True,
    )
    version(
        "1.4.0",
        sha256="204cded54046547cb3eb4c7874bdf45892fedc58b0d104195c59d2972cba51d3",
        deprecated=True,
    )
    version(
        "1.3.6",
        sha256="b5343369e7fdf67572f887d81f8d2b938f099fb39c876d96430d747935960d51",
        deprecated=True,
    )
    version(
        "1.3.5",
        sha256="fe1c977da952edf1056915b2df67ae2203ef06065d4e4901a237c902329306b2",
        deprecated=True,
    )
    version(
        "1.3.4",
        sha256="c6ccfdd7c967e5c36dde8711f369c4ac669a16632b79fa0dcaf7e772b7a47397",
        deprecated=True,
    )
    version(
        "1.3.3",
        sha256="94a274ab4898cdb131f4e3867c4e15f7e16bc2823303d2afcbafee0242f0838d",
        deprecated=True,
    )
    version(
        "1.3.2",
        sha256="483910727e1a15843b93d9f2db1fc87e27804de9c74da13cc32cd4bd0d35e079",
        deprecated=True,
    )
    # version "1.3.1" has security vulnerability CVE-2024-3727
    # see also https://github.com/advisories/GHSA-6wvf-f2vw-3425
    version(
        "1.2.5",
        sha256="606b67ef97683e1420401718687d258b1034fdf2edae72eeacd0828dffbfc2c2",
        deprecated=True,
    )
    version(
        "1.1.9",
        sha256="c615777539154288542cf393d3fd44c04ccb3260bc6330dc324d4e4ebe902bfa",
        deprecated=True,
    )
    version(
        "1.1.7",
        sha256="e6d3956a26c3965703402e17f153ba07f59bf710068806462b314d2d04e825e7",
        deprecated=True,
    )
    version(
        "1.1.6",
        sha256="5f32d305279a51ce8bdbe69e733c4ac12b1efdcb77758fab8ec9463e96a8fd82",
        deprecated=True,
    )
    version(
        "1.1.5",
        sha256="3eadb26b6656a89a111abe29c7e50eab0023e9a8718f1e77e46ca871398bfa67",
        deprecated=True,
    )
    version(
        "1.1.4",
        sha256="b1ab9d5842002803e66da8f456ee00f352ea2bb43436d5b668f19ef7475ed4a5",
        deprecated=True,
    )
    version(
        "1.1.3",
        sha256="c7bf7f4d5955e1868739627928238d02f94ca9fd0caf110b0243d65548427899",
        deprecated=True,
    )
    version(
        "1.0.2",
        sha256="2d7a9d0a76d5574459d249c3415e21423980d9154ce85e8c34b0600782a7dfd3",
        deprecated=True,
    )

    variant("libsubid", default=True, when="@1.4:", description="Enable libsubid support")

    depends_on("c", type="build")  # generated

    depends_on("e2fsprogs@1.47:+fuse2fs", type="run")
    depends_on("go@1.17.5:", when="@1.1.0:")
    depends_on("go@1.19:", when="@1.2:")
    depends_on("go@1.20:", when="@1.3:")
    depends_on("go@1.22.7:", when="@1.4:")
    depends_on("go@1.23.6:", when="@1.4.1:")
    depends_on("go@1.25.7:", when="@1.5:")
    depends_on("go@1.26.10:", when="@1.6:")
    depends_on("gocryptfs@2.4:", type="run", when="@1.3:")
    depends_on("squashfuse", type="run")
    depends_on("squashfuse@0.5.1:", type="run", when="@1.3:")
    depends_on("fuse-overlayfs", type="run")
    depends_on("fuse-overlayfs@1.13:", type="run", when="@1.3:")

    depends_on("shadow", when="+libsubid")

    singularity_org = "apptainer"
    singularity_name = "apptainer"
    singularity_security_urls = (
        "https://apptainer.org/docs/admin/main/security.html",
        "https://apptainer.org/docs/admin/main/admin_quickstart.html#apptainer-security",
    )

    # Override config options from SingularityBase
    @property
    def config_options(self):
        spec = self.spec
        options = []
        if spec.satisfies("@1.1.0: +suid"):
            options.append("--with-suid")
        if spec.satisfies("@1.4: ~libsubid"):
            options.append("--without-libsubid")
        return options

    def flag_handler(self, name, flags):
        # The package does not build with C dialects newer than gnu17, so set gnu17
        # for GCC 15 and newer which default to gnu23
        if name == "cflags":
            # injected -O flags break compilation of some go modules
            # eg libseccomp-golang
            flags = [f for f in flags if not f.startswith("-O")]
            if self.spec.satisfies("%gcc@15:"):
                flags.append("-std=gnu17")
        return (flags, None, None)

    # They started vendoring the fuse bits and assume they'll be in the
    # libexec/apptainer prefix as a result. When singularity is run with
    # suid it doesn't search the user's $PATH for security reasons.
    # Since we don't use the vendored deps and instead install them in
    # their own prefixes they are not found by default.
    # This is likely only relevant for 1.3:, but it should be fine everywhere
    @run_after("install")
    def fix_binary_path(self):
        for i in [
            s for s in ["e2fsprogs", "gocryptfs", "squashfuse", "fuse-overlayfs"] if s in self.spec
        ]:
            for binary in glob(join_path(self.spec[i].prefix.bin, "*")):
                symlink(
                    binary, join_path(self.spec.prefix.libexec.apptainer.bin, basename(binary))
                )
