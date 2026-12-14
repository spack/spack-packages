# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyCssParser(PythonPackage):
    """A CSS Cascading Style Sheets library for Python."""

    homepage = "https://github.com/ebook-utils/css-parser"
    pypi = "css-parser/css-parser-1.0.9.tar.gz"

    maintainers("LydDeb")

    license("LGPL-3.0-or-later")

    version("1.1.2", sha256="51410c9969c111287a2009f9486a1208725194b27d77ba9c3224a0f1ca20d2f5")
    version("1.0.10", sha256="bf1e972ad33344e93206964fb4cd908d9ddef9fcd0c01fa93e0d734675394363")
    version("1.0.9", sha256="196db822cef22745af6a58d180cf8206949ced58b48f5f3ee98f1de1627495bb")

    depends_on("py-setuptools", type="build")
    depends_on("py-setuptools@77:", when="@1.1:", type="build")

    def url_for_version(self, version):
        name = "css_parser" if version >= Version("1.1") else "css-parser"
        return (
            f"https://files.pythonhosted.org/packages/source/c/css-parser/{name}-{version}.tar.gz"
        )

    @property
    def all_urls(self):
        # Let Spack discover releases under both distribution filenames.
        return [self.url_for_version(v) for v in self.versions]
