# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)
from spack_repo.builtin.build_systems.makefile import MakefilePackage

from spack.package import *


class Lcov(MakefilePackage):
    """LCOV is a graphical front-end for GCC's coverage testing tool gcov.
    It collects gcov data for multiple source files and creates HTML pages
    containing the source code annotated with coverage information. It also
    adds overview pages for easy navigation within the file structure. LCOV
    supports statement, function and branch coverage measurement."""

    homepage = "https://ltp.sourceforge.net/coverage/lcov.php"
    url = "https://github.com/linux-test-project/lcov/releases/download/v2.0/lcov-2.0.tar.gz"
    git = "https://github.com/linux-test-project/lcov.git"

    maintainers("KineticTheory")

    license("GPL-2.0-or-later")

    version("master", branch="master")
    version("2.6", sha256="67a45db99b8ef0260c3fac9a2e3749fd8fa350a15e235dd3c29b356d97755c75")
    version("2.5", sha256="7e5e5a154bd5f3557659c328cab376764e7abd238bb403c424472c296b175126")
    version("2.4", sha256="3457825c6b2fe4ef77c782b82a23875c84a3c955243823f05d8f2dec0d455820")
    version("2.3.2", sha256="6fed6cf48757d5083202be3356dfa6d64afa12d96d691745fad7e4c9ebe90bfa")
    version("2.3.1", sha256="b3017679472d5fcca727254493d0eb44253c564c2c8384f86965ba9c90116704")
    version("2.0", sha256="1857bb18e27abe8bcec701a907d5c47e01db4d4c512fc098d1a6acd29267bf46")
    version("1.16", sha256="987031ad5528c8a746d4b52b380bc1bffe412de1f2b9c2ba5224995668e3240b")
    version("1.15", sha256="c1cda2fa33bec9aa2c2c73c87226cfe97de0831887176b45ee523c5e30f8053a")
    version("1.14", sha256="14995699187440e0ae4da57fe3a64adc0a3c5cf14feab971f8db38fb7d8f071a")

    variant(
        "xs",
        default=True,
        when="@2.6:",
        description="Build the C++ XS extension (for improved performance)",
    )
    variant(
        "doc", default=True, when="@2.5:", description="Build man and HTML format documentation"
    )

    conflicts("~doc", when="@2.5", msg="documentation cannot be deactivated in lcov 2.5")

    depends_on("cxx", type="build", when="+xs")

    # dependencies from
    # https://github.com/linux-test-project/lcov/blob/02ece21d54ccd16255d74f8b00f8875b6c15653a/README#L91-L111
    depends_on("perl", type=("build", "run"))
    depends_on("perl-b-hooks-endofscope", type=("run"))
    depends_on("perl-capture-tiny", type=("run"))
    depends_on("perl-class-inspector", type=("run"))
    depends_on("perl-class-singleton", type=("run"))
    depends_on("perl-datetime", type=("run"))
    depends_on("perl-datetime-locale", type=("run"))
    depends_on("perl-datetime-timezone", type=("run"))
    depends_on("perl-devel-cover", type=("run"))
    depends_on("perl-devel-stacktrace", type=("run"))
    depends_on("perl-digest-md5", type=("run"))
    depends_on("perl-eval-closure", type=("run"))
    depends_on("perl-exception-class", type=("run"))
    depends_on("perl-file-sharedir", type=("run"))
    depends_on("perl-file-spec", type=("run"))
    depends_on("perl-json", type=("run"))
    depends_on("perl-memory-process", type=("run"))
    depends_on("perl-module-implementation", type=("run"))
    depends_on("perl-mro-compat", type=("run"))
    depends_on("perl-namespace-clean", type=("run"))
    depends_on("perl-package-stash", type=("run"))
    depends_on("perl-params-validationcompiler", type=("run"))
    depends_on("perl-role-tiny", type=("run"))
    depends_on("perl-specio", type=("run"))
    depends_on("perl-sub-identify", type=("run"))
    depends_on("perl-time-hires", type=("run"))
    depends_on("perl-timedate", type=("run"))

    # lib/LcovUtil/Makefile.PL loads lcovutil.pm to derive error ids
    with default_args(type="build", when="+xs"):
        depends_on("perl-capture-tiny")
        depends_on("perl-datetime")
        depends_on("perl-devel-stacktrace")

    with default_args(when="+doc"):
        depends_on("py-sphinx", type=("build"))
        depends_on("py-sphinx-rtd-theme", type=("build"))

    def install(self, spec, prefix):
        env = {
            "LCOV_PERL_PATH": self.spec["perl"].command.path,
            "DESTDIR": "",
            "PREFIX": prefix,
        }

        if spec.satisfies("~xs"):
            env["LCOV_NO_XS"] = "1"
        if spec.satisfies("~doc"):
            env["LCOV_NO_DOC"] = "1"

        make(*(f"{key}={value}" for key, value in env.items()), "install")
