# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyCairosvg(PythonPackage):
    """
    CairoSVG is an SVG converter based on Cairo.
    It can export SVG files to PDF, EPS, PS, and PNG files.
    """

    homepage = "https://cairosvg.org/"
    pypi = "CairoSVG/CairoSVG-2.7.1.tar.gz"

    version("2.9.1", sha256="861bc28ad97ce4f537d50eb3d6ee97a7afcccec9c61ac25c4e7d073fe409aec7")
    # CVE-2026-31899, CVE-2026-107378
    version(
        "2.7.1",
        sha256="432531d72347291b9a9ebfb6777026b607563fd8719c46ee742db0aef7271ba0",
        deprecated=True,
    )

    depends_on("python@3.10:", when="@2.9:", type=("build", "run"))
    depends_on("python@3.5:", type=("build", "run"))
    depends_on("py-setuptools", type="build")
    depends_on("py-cairocffi", type=("build", "run"))
    depends_on("py-cssselect2", type=("build", "run"))
    depends_on("py-defusedxml", type=("build", "run"))
    depends_on("py-pillow", type=("build", "run"))
    depends_on("py-tinycss2", type=("build", "run"))

    def url_for_version(self, version):
        name = "cairosvg" if version >= Version("2.8.0") else "CairoSVG"
        return f"https://files.pythonhosted.org/packages/source/C/CairoSVG/{name}-{version}.tar.gz"
