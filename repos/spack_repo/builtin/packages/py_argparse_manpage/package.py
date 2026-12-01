# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyArgparseManpage(PythonPackage):
    """Build manual page from python's ArgumentParser object."""

    homepage = "https://github.com/praiskup/argparse-manpage"
    pypi = "argparse-manpage/argparse-manpage-4.5.tar.gz"

    maintainers("robertexternbrink")

    license("Apache-2.0")

    version(
        "4.8",
        sha256="d55ce1c246479ddd82871170a8cc543a6831bb68c87a298e47f0663a9330b74f",
        url="https://files.pythonhosted.org/packages/93/1d/7cad52af343d6445fdfff5dfc603259ea4404f9cd55e30f2d0699a3b2836/argparse_manpage-4.8.tar.gz",
    )
    version("4.6", sha256="0b659d70fd142876da41c2918bd6de4d027875720b0e4672d6443b51198dbb62")
    version("4.5", sha256="213c061878a10bf0e40f6a293382f6e82409e5110d0683b16ebf87f903d604db")

    variant("setuptools", default=False, description="Enable the setuptools.builds_meta backend")

    depends_on("py-setuptools", type="build")
    depends_on("py-packaging", type="build")

    depends_on("py-tomli", when="^python@3:3.10", type=("build", "run"))
    depends_on("py-toml", when="^python@:2", type=("build", "run"))

    depends_on("py-setuptools", when="+setuptools", type=("build", "run"))
