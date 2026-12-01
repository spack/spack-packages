# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)


from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyMarkdownItPy(PythonPackage):
    """Markdown parser, done right.
    100% CommonMark support, extensions, syntax plugins & high speed"""

    homepage = "https://github.com/executablebooks/markdown-it-py"
    git = "https://github.com/executablebooks/markdown-it-py"
    pypi = "markdown-it-py/markdown_it_py-1.1.0.tar.gz"

    maintainers("robertexternbrink")

    license("MIT")

    version("4.3.0", sha256="91a58fa5b72c71a40cf7177250fd767480d7a2bb3ac426ccfb76fb90305fdaaa")
    version("4.2.0", sha256="04a21681d6fbb623de53f6f364d352309d4094dd4194040a10fd51833e418d49")
    version("4.0.0", sha256="cb0a2b4aa34f932c007117b194e945bd74e0ec24133ceb5bac59009cda1cb9f3")
    version("3.0.0", sha256="e3f60a94fa066dc52ec76661e37c851cb232d92f9886b15cb560aaada2df8feb")
    version("2.2.0", sha256="7c9a5e412688bc771c67432cbfebcdd686c93ce6484913dccf06cb5a0bea35a1")
    version("1.1.0", sha256="36be6bb3ad987bfdb839f5ba78ddf094552ca38ccbd784ae4f74a4e1419fc6e3")

    variant("linkify", default=False, description="Linkify support")

    depends_on("python@3.10:", when="@4:", type=("build", "run"))
    depends_on("python@3.8:", when="@2.1:", type=("build", "run"))
    depends_on("python@3.6:3", when="@:2.0", type=("build", "run"))
    depends_on("py-flit-core@3.4:3", when="@2.1:4.2", type="build")
    depends_on("py-flit-core@3.4:4", when="@4.3:", type="build")

    depends_on("py-mdurl@0.1:0", when="@2:", type=("build", "run"))

    depends_on("py-linkify-it-py@1.0", when="@1.1.0+linkify", type=("build", "run"))
    depends_on("py-linkify-it-py@1:2", when="@2.2:+linkify", type=("build", "run"))

    # Historical dependencies
    depends_on("py-setuptools", when="@:2.0", type="build")
    depends_on("py-attrs@19:21", when="@:2.0", type=("build", "run"))
    depends_on("py-typing-extensions@3.7.4:", when="@:2 ^python@:3.7", type=("build", "run"))

    def url_for_version(self, version):
        url = "https://files.pythonhosted.org/packages/source/m/{0}/{0}-{1}.tar.gz"
        if version >= Version("4"):
            name = "markdown_it_py"
        else:
            name = "markdown-it-py"
        return url.format(name, version)
