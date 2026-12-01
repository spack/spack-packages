# Copyright Spack Project Developers. See COPYRIGHT file for details.
#
# SPDX-License-Identifier: (Apache-2.0 OR MIT)

from spack_repo.builtin.build_systems.python import PythonPackage

from spack.package import *


class PyPycparser(PythonPackage):
    """A complete parser of the C language, written in pure python."""

    homepage = "https://github.com/eliben/pycparser"
    pypi = "pycparser/pycparser-2.19.tar.gz"

    maintainers("robertexternbrink")

    license("BSD-3-Clause")

    version("3.12", sha256="f03387877eab82ce01bbdfd0ba7252ee55a90b1c708d5129e2ce915475cf1db6")
    version("3.0", sha256="600f49d217304a5902ac3c37e1281c9fe94e4d0489de643a9504c5cdfdfc6b29")
    version("2.23", sha256="78816d4f24add8f10a06d6f05b4d424ad9e96cfebf68a4ddc99c65c0720d00c2")
    version("2.21", sha256="e644fdec12f7872f86c58ff790da456218b10f863970249516d60a5eaca77206")
    version("2.20", sha256="2d475327684562c3a96cc71adf7dc8c4f0565175cf86b6d7a404ff4c771f15f0")
    version("2.19", sha256="a988718abfad80b6b157acce7bf130a30876d27603738ac39f140993246b25b3")
    version("2.18", sha256="99a8ca03e29851d96616ad0404b4aad7d9ee16f25c9f9708a11faf2810f7b226")
    version("2.17", sha256="0aac31e917c24cb3357f5a4d5566f2cc91a19ca41862f6c3c22dc60a629673b6")
    version("2.13", sha256="b399599a8a0e386bfcbc5e01a38d79dd6e926781f9e358cd5512f41ab7d20eb7")

    with default_args(type="build"):
        depends_on("c")
        depends_on("py-setuptools@77.0.3:", when="@3.12:")

        # Upstream repo indicates py-setuptools@69, but a newer version
        # is required to compile this package.
        # See: https://github.com/spack/spack-packages/pull/5356
        depends_on("py-setuptools@77:", when="@3:")
        depends_on("py-setuptools")

    with default_args(type=("build", "run")):
        depends_on("python@3.11:", when="@3.12:")
        depends_on("python@3.10:", when="@3:")
        depends_on("python@3.8:", when="@2.22:")
