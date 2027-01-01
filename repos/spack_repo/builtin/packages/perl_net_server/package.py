# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.perl import PerlPackage

from spack.package import *


class PerlNetServer(PerlPackage):
    """Extensible Perl internet server"""

    homepage = "https://metacpan.org/pod/Net::Server"
    url = "https://cpan.metacpan.org/authors/id/R/RH/RHANDOM/Net-Server-2.014.tar.gz"

    maintainers("EbiArnie")

    license("Artistic-1.0-Perl OR GPL-1.0-or-later")

    version(
        "2.018",
        sha256="4d6bd1adb0de600d6b44b9a8629b943fe86700b055186791ea397b7cf3a456b3",
        url="https://cpan.metacpan.org/authors/id/B/BB/BBB/Net-Server-2.018.tar.gz",
    )
    version(
        "2.014",
        sha256="3406b9ca5a662a0075eed47fb78de1316b601c94f62a0ee34a5544db9baa3720",
        deprecated=True,
    )

    # CPAN Security Group fixes for 2.018, including EOF handling and privilege dropping.
    with when("@2.018"):
        patch(
            "https://security.metacpan.org/patches/N/Net-Server/2.018/CVE-2026-124290-r1.patch",
            sha256="cf3b249811fd456876d2ac009ef240e068ac9e1c4a155eb4811df9dcf6f8b3a1",
        )
        patch(
            "https://security.metacpan.org/patches/N/Net-Server/2.018/CVE-2026-124291-r1.patch",
            sha256="cde15760b46779d35bdb1a93ec21c783200e95128605fc00f3672c8e043dbb1e",
        )
        patch(
            "https://security.metacpan.org/patches/N/Net-Server/2.018/CVE-2026-124292-r1.patch",
            sha256="f4e2205f7d7d61da1031d7aa388aabdcfae791821a3c66e995007176043752cf",
        )
        patch(
            "https://security.metacpan.org/patches/N/Net-Server/2.018/CVE-2026-124293-r1.patch",
            sha256="b998851004834a43af834f9da64d0a8ba36a9e71436e2a1233fbd51d71b4528d",
        )
        patch(
            "https://security.metacpan.org/patches/N/Net-Server/2.018/CVE-2026-124294-r1.patch",
            sha256="d5ff44d9437cf9f0d9287a1f23b7a3e843ac742f9a3f53d1fa88c20260bc0005",
        )
        patch(
            "https://security.metacpan.org/patches/N/Net-Server/2.018/CVE-2026-124295-r1.patch",
            sha256="c0674cdb291b934fed5de63013c3e15c6a92ffc78bc63f1d5c580cadb655a797",
        )
        patch(
            "https://security.metacpan.org/patches/N/Net-Server/2.018/CVE-2026-124296-r1.patch",
            sha256="a9433d86398850666f809a22325e096b02f40bdb8dfcc7b4574724f6bd5c4288",
        )
        patch(
            "https://security.metacpan.org/patches/N/Net-Server/2.018/CVE-2026-124297-r1.patch",
            sha256="86df47edd77e876b95929d0cf623160ef2ca81b798cb4762e77775a4c3f62c59",
        )
        patch(
            "https://security.metacpan.org/patches/N/Net-Server/2.018/CVE-2026-124298-r1.patch",
            sha256="27fb2e5f84066143007c0cc5d66edddf135858e9de721df493197c6155f30b4c",
        )
        patch(
            "https://security.metacpan.org/patches/N/Net-Server/2.018/CVE-2026-124299-r1.patch",
            sha256="bfdec963c1133e6d7eeba65577f5d8bffebc4e3eba955b7459a6328240709c92",
        )
        patch(
            "https://security.metacpan.org/patches/N/Net-Server/2.018/CVE-2026-124300-r1.patch",
            sha256="aed51bf808d144ec33a9cdd7b22c581014c8519102b9813b27c6dc906abb8c78",
        )
        patch(
            "https://security.metacpan.org/patches/N/Net-Server/2.018/CVE-2026-124301-r1.patch",
            sha256="60c3b1d3f35dba104fca4cc37a4371a7973a91b4a5141507ac28cae810560b55",
        )
        patch(
            "https://security.metacpan.org/patches/N/Net-Server/2.018/CVE-2026-124302-r1.patch",
            sha256="1a97f118131d9a1c98a8950d3f01aa9699ed7f54da39155ccfe0847bbeb0eb64",
        )
        patch(
            "https://security.metacpan.org/patches/N/Net-Server/2.018/CVE-2026-124303-r1.patch",
            sha256="a766bf5f48c38aaedf7c16118a8a30065e4d3bfce6f5ee1df479a11830da94be",
        )
        patch(
            "https://security.metacpan.org/patches/N/Net-Server/2.018/CVE-2026-124304-r1.patch",
            sha256="4989e9f079ac7cc29313fe3eebfd93c151cb477c14b742a9f7825ef558ed7b6a",
        )
        patch(
            "https://security.metacpan.org/patches/N/Net-Server/2.018/CVE-2026-124305-r1.patch",
            sha256="3ac982a306f3580a5432922d2664b25725e69569d1e936ac058e0f19111f6476",
        )
        patch(
            "https://security.metacpan.org/patches/N/Net-Server/2.018/CVE-2026-124306-r1.patch",
            sha256="0e3fe26bb52a3ef65ae7c3ab8a57c0b55a21dd6367cd232dee56654e9d88593f",
        )
        patch(
            "https://security.metacpan.org/patches/N/Net-Server/2.018/CVE-2026-135843-r1.patch",
            sha256="214462f3604e423d4bfa59e73b2de65f1d4a961c8db6c2cf3d3c4e8ec838ef08",
        )

    depends_on("perl-io-socket-ssl", type="test")
