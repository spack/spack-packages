# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPptxToolkit(PythonPackage):
    """Merge PowerPoint (.pptx) decks and compress embedded images locally."""

    homepage = "https://aippt.org/merge-ppt"
    pypi = "pptx-toolkit/pptx_toolkit-0.2.1.tar.gz"

    maintainers("dunwar")

    license("MIT")

    version("0.2.1", sha256="2a5ebd5db4926a177ed97a90286303879f4b77709949b00aa0f09d1b500ade96")

    depends_on("py-setuptools", type="build")
    depends_on("py-python-pptx@0.6.21:", type=("build", "run"))
    depends_on("pil@10:", type=("build", "run"))
