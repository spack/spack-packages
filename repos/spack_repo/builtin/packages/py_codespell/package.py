# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyCodespell(PythonPackage):
    """check code for common misspellings"""

    homepage = "https://github.com/codespell-project/codespell"
    pypi = "codespell/codespell-2.2.6.tar.gz"

    maintainers("robertexternbrink")

    license("GPL-2.0", checked_by="cmelone")

    version("2.4.3", sha256="cbe085e331227b37bb86ef8bddd08dc768c704ee9a07ca869852c093fa2793e2")
    version("2.4.1", sha256="299fcdcb09d23e81e35a671bbe746d5ad7e8385972e65dbb833a2eaac33c01e5")
    version("2.3.0", sha256="360c7d10f75e65f67bad720af7007e1060a5d395670ec11a7ed1fed9dd17471f")
    version("2.2.6", sha256="a8c65d8eb3faa03deabab6b3bbe798bea72e1799c7e9e955d57eca4096abcff9")

    depends_on("python@3.9:", when="@2.4.2:", type=("build", "run"))
    depends_on("py-setuptools@77:", when="@2.4.2:", type="build")
    depends_on("py-setuptools@64.0:", when="@:2.4.1", type="build")
    depends_on("py-setuptools-scm@6.2: +toml", type="build")
    conflicts("^py-setuptools-scm@8.0.0")
