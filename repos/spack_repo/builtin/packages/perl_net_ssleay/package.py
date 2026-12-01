# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.perl import PerlPackage

from spack.package import *


class PerlNetSsleay(PerlPackage):
    """Perl extension for using OpenSSL"""

    homepage = "https://metacpan.org/pod/Net::SSLeay"
    url = "https://cpan.metacpan.org/authors/id/C/CH/CHRISN/Net-SSLeay-1.94.tar.gz"

    maintainers("robertexternbrink")

    license("Artistic-2.0")

    version(
        "1.96",
        sha256="ab213691685fb2a576c669cbc8d9266f8165a31563ad15b7c4030b94adfc0753",
        url="https://cpan.metacpan.org/authors/id/C/CH/CHRISN/Net-SSLeay-1.96.tar.gz",
    )
    version("1.94", sha256="9d7be8a56d1bedda05c425306cc504ba134307e0c09bda4a788c98744ebcd95d")
    version("1.85", sha256="9d8188b9fb1cae3bd791979c20554925d5e94a138d00414f1a6814549927b0c8")
    version("1.82", sha256="5895c519c9986a5e5af88e3b8884bbdc70e709ee829dc6abb9f53155c347c7e5")

    depends_on("c", type="build")  # generated

    depends_on("openssl")
    # OpenSSL 4 support first appeared in 1.97_01.
    depends_on("openssl@:3", when="@:1.96")
    depends_on("zlib-api", when="platform=linux", type="link")

    def configure(self, spec, prefix):
        self.build_method = "Makefile.PL"
        self.build_executable = make
        options = ["Makefile.PL", f"INSTALL_BASE={prefix}"]
        if spec.satisfies("platform=linux"):
            # MakeMaker otherwise uses the compiler recorded in Perl's Config and
            # searches that installation's library paths when resolving -lz.
            libraries = spec["openssl"].libs + spec["zlib-api"].libs
            options.extend([f"CC={spack_cc}", f"LD={spack_cc}", f"LIBS={libraries.ld_flags}"])

        # Do you want to run external tests?
        config_answers = ["\n"]
        config_answers_filename = "spack-config.in"

        with open(config_answers_filename, "w") as f:
            f.writelines(config_answers)

        with open(config_answers_filename, "r") as f:
            env["OPENSSL_PREFIX"] = self.spec["openssl"].prefix
            perl(*options, input=f)

    def url_for_version(self, version):
        if self.spec.satisfies("@1.86:"):
            return f"https://cpan.metacpan.org/authors/id/C/CH/CHRISN/Net-SSLeay-{version}.tar.gz"
        else:
            return f"http://search.cpan.org/CPAN/authors/id/M/MI/MIKEM/Net-SSLeay-{version}.tar.gz"
